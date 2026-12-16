import csv
import sqlite3
from pathlib import Path

HERE = Path(__file__).parent


def sql(name):
    return (HERE / name).read_text(encoding="utf-8")


with sqlite3.connect(":memory:") as db:
    db.executescript(sql("log.sql"))
    frequent = db.execute(sql("zero_results.sql")).fetchall()
    metrics = db.execute(sql("conversion.sql")).fetchone()
    # Кандидаты в словарь должны встречаться в выдаче с переходом.
    successful = db.execute("""
        SELECT DISTINCT query FROM searches JOIN clicks USING (search_id)
    """).fetchall()

with (HERE / "synonyms.csv").open(encoding="utf-8") as file:
    synonyms = list(csv.DictReader(file))

assert sorted(row["query"] for row in synonyms) == sorted(row[0] for row in frequent)
assert all((row["replacement"],) in successful for row in synonyms)
assert metrics == (9, 4, 44.4)
print("Запрос | пустых выдач | сессий")
for row in frequent:
    print(*row, sep=" | ")
print(f"Сессии с переходом: {metrics[1]} из {metrics[0]} ({metrics[2]}%)")
