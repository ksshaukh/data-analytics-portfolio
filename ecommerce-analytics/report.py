import sqlite3
from pathlib import Path

HERE = Path(__file__).parent


def sql(name):
    return (HERE / name).read_text(encoding="utf-8")


with sqlite3.connect(":memory:") as db:
    db.executescript(sql("Store_Analytics.sql"))
    funnel = db.execute(sql("funnel.sql")).fetchall()
    revenue = db.execute(sql("revenue.sql")).fetchall()
    direct_join = db.execute(sql("wrong_join.sql")).fetchone()[0]
    control = db.execute(sql("control.sql")).fetchone()[0]

print("Устройство | начали | отправили | оплатили | конверсия, %")
for row in funnel:
    print(*row, sep=" | ")
print("Категория | продажи | возвраты | итог, ₽")
for row in revenue:
    print(*row, sep=" | ")

net = sum(net_rub for _, _, _, net_rub in revenue)
print(f"Прямой JOIN: {direct_join} ₽, после агрегации: {net} ₽, сверка: {control} ₽")
assert net == control == 3900
assert direct_join - net == 1200
assert set(funnel) == {("mobile", 4, 2, 1, 25.0), ("desktop", 4, 3, 2, 50.0)}
assert set(revenue) == {("Книги", 2200, 500, 1700), ("Игры", 2300, 100, 2200)}
