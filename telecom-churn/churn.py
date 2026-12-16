"""Прогноз отключений в следующие 30 дней на синтетических данных."""
import math
import random
import sqlite3
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LogisticRegression

LIMIT = 100
FEATURES = ["plan_b", "is_new", "usage_drop", "repeat_calls"]


def sigmoid(value):
    return 1 / (1 + math.exp(-value))


def generate_rows():
    rng = random.Random(42)
    for user_id in range(5000):
        plan = rng.choice(["A", "B"])
        new = int(rng.random() < (0.8 if plan == "A" else 0.2))
        # Падение трафика и повторные обращения за предыдущие 30 дней.
        usage_drop = int(rng.random() < 0.25)
        repeat_calls = int(rng.random() < 0.15)
        risk = sigmoid(-3.7 + 1.8 * new + 1.4 * usage_drop
                       + 0.9 * repeat_calls + 0.5 * (plan == "B"))
        churn = int(rng.random() < risk)
        yield user_id, plan, new, usage_drop, repeat_calls, churn


def main():
    columns = ["id", "plan", "is_new", "usage_drop", "repeat_calls", "churn"]
    clients = pd.DataFrame(generate_rows(), columns=columns)
    assert clients.id.is_unique and len(clients) == 5000

    with sqlite3.connect(":memory:") as db:
        clients.to_sql("clients", db, index=False)
        query = Path(__file__).with_name("rates.sql").read_text(encoding="utf-8")
        print(pd.read_sql_query(query, db).to_string(index=False))

    clients["plan_b"] = (clients.plan == "B").astype(int)
    # ID задаёт порядок независимых наблюдений и не участвует в прогнозе.
    train = clients[clients.id < 4000]
    test = clients[clients.id >= 4000]
    assert len(test) == 1000 and not set(train.id).intersection(test.id)
    assert {"id", "churn"}.isdisjoint(FEATURES)

    model = LogisticRegression()
    model.fit(train[FEATURES], train.churn)
    scores = model.predict_proba(test[FEATURES])[:, 1]

    # При равных оценках берём меньший ID. Метки смотрим после отбора.
    ranked = test[["id"]].assign(score=scores).sort_values(
        ["score", "id"], ascending=[False, True]
    )
    selected = ranked.head(LIMIT)
    assert len(selected) == LIMIT
    hits = test.loc[selected.index, "churn"].sum()
    expected = LIMIT * test.churn.mean()
    print(f"Отключения в тесте: {test.churn.sum()} из {len(test)}")
    print(f"В первых {LIMIT}: {hits}, случайно в среднем: {expected:.1f}")
    print(f"Отношение долей (lift): {hits / expected:.2f}")


if __name__ == "__main__":
    main()
