from pathlib import Path

import pandas as pd
import xlsxwriter
from openpyxl import load_workbook

HERE = Path(__file__).parent


def prepare_leads():
    leads = pd.read_csv(HERE / "leads.csv").drop_duplicates()
    payments = pd.read_csv(HERE / "payments.csv").drop_duplicates()
    # Конфликтующие версии одной записи требуют разбора.
    assert leads.lead_id.is_unique and payments.payment_id.is_unique
    assert payments.lead_id.isin(leads.lead_id).all()
    assert (payments.amount_rub > 0).all()

    counts = payments.groupby("lead_id").size().rename("payments")
    # Сохраняем и заявки без платежей, иначе знаменатель будет занижен.
    data = leads.merge(counts, on="lead_id", how="left", validate="one_to_one")
    data["payments"] = data.payments.fillna(0).astype(int)
    data["paid"] = data.payments > 0
    return data


def write_excel(data, summary, path):
    with xlsxwriter.Workbook(path) as book:
        report = book.add_worksheet("Каналы")
        details = book.add_worksheet("Заявки")
        header = book.add_format({"bold": True, "bg_color": "#164459", "font_color": "white"})
        percent = book.add_format({"num_format": "0.0%"})
        for sheet in (report, details):
            sheet.set_column("A:E", 19)
            sheet.freeze_panes(1, 0)
            sheet.set_row(0, 24)
        details.write_row(0, 0, ["ID заявки", "Канал", "Платежи"], header)
        columns = data[["lead_id", "channel", "payments"]]
        for row, values in enumerate(columns.itertuples(index=False), 1):
            details.write_row(row, 0, values)

        report.write_row(0, 0, ["Канал", "Заявки", "С оплатой", "Платежи", "Конверсия"], header)
        channels = f"'Заявки'!B2:B{len(data) + 1}"
        payments = f"'Заявки'!C2:C{len(data) + 1}"
        # Сохраняем также результаты pandas для просмотра без пересчёта Excel.
        for i, row in enumerate(summary.itertuples(), 2):
            report.write(f"A{i}", row.Index)
            report.write_formula(f"B{i}", f"=COUNTIF({channels},A{i})", None, row.leads)
            report.write_formula(f"C{i}", f'=COUNTIFS({channels},A{i},{payments},">0")', None, row.paid)
            report.write_formula(f"D{i}", f"=SUMIF({channels},A{i},{payments})", None, row.payments)
            report.write_formula(f"E{i}", f"=IF(B{i}=0,0,C{i}/B{i})", percent, row.conversion)


data = prepare_leads()
summary = data.groupby("channel").agg(
    leads=("lead_id", "nunique"), paid=("paid", "sum"), payments=("payments", "sum")
)
summary["conversion"] = summary.paid / summary.leads
assert summary.leads.sum() == 9 and summary.paid.sum() == 3
assert summary.loc["Поиск"].tolist() == [3, 2, 3, 2 / 3]
assert summary.loc["Баннеры", "conversion"] == 0
assert summary.loc["Соцсети", "conversion"] == 0.5
path = HERE / "report.xlsx"
write_excel(data, summary, path)
book = load_workbook(path, data_only=True)
assert list(book["Каналы"].values)[1:] == list(summary.itertuples(name=None))
book.close()
print(summary.to_string())
