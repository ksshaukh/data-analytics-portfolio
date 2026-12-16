import csv
import sqlite3
from pathlib import Path

HERE = Path(__file__).parent


def sql(name):
    return (HERE / name).read_text(encoding="utf-8")


with sqlite3.connect(":memory:") as db:
    db.executescript(sql("log.sql"))
    frequent = db.execute(sql("zero_results.sql")).fetchall()
    sessions, clicked, click_pct = db.execute(sql("conversion.sql")).fetchone()
    clicked_queries = db.execute("""
        SELECT DISTINCT query FROM searches JOIN clicks USING (search_id)
    """).fetchall()

with (HERE / "synonyms.csv").open(encoding="utf-8") as file:
    synonyms = list(csv.DictReader(file))

frequent_queries = [query for query, _, _ in frequent]
assert sorted(row["query"] for row in synonyms) == sorted(frequent_queries)
successful = {query for (query,) in clicked_queries}
assert all(row["replacement"] in successful for row in synonyms)
assert (sessions, clicked, click_pct) == (9, 4, 44.4)
print("Запрос | пустых выдач | сессий")
for row in frequent:
    print(*row, sep=" | ")
print(f"Сессии с переходом: {clicked} из {sessions} ({click_pct}%)")
