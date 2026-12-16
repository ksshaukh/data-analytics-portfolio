PRAGMA foreign_keys = ON;
-- Учебный пример для SQLite. Все данные условные.
CREATE TABLE checkout (
    session_id INTEGER PRIMARY KEY,
    device TEXT NOT NULL,
    submitted INTEGER NOT NULL
);
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    session_id INTEGER UNIQUE NOT NULL REFERENCES checkout(session_id),
    paid_at TEXT
);
CREATE TABLE items (
    item_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL REFERENCES orders(order_id),
    category TEXT NOT NULL,
    amount_rub INTEGER NOT NULL
);
CREATE TABLE refunds (
    refund_id INTEGER PRIMARY KEY,
    item_id INTEGER NOT NULL REFERENCES items(item_id),
    amount_rub INTEGER NOT NULL
);
INSERT INTO checkout VALUES
    (1,'mobile',1),(2,'mobile',0),(3,'mobile',1),(4,'mobile',0),
    (5,'desktop',1),(6,'desktop',1),(7,'desktop',1),(8,'desktop',0);
INSERT INTO orders VALUES
    (11,1,'2026-12-01'),(12,3,NULL),(13,5,'2026-12-02'),
    (14,6,'2026-12-02'),(15,7,NULL);
INSERT INTO items VALUES
    (101,11,'Книги',1200),(102,11,'Игры',800),(103,12,'Игры',900),
    (104,13,'Книги',1000),(105,14,'Игры',1500),(106,15,'Книги',500);
INSERT INTO refunds VALUES (1,101,200),(2,101,300),(3,105,100);
