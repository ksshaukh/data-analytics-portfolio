PRAGMA foreign_keys = ON;
CREATE TABLE sessions (
    session_id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL
);
CREATE TABLE searches (
    search_id INTEGER PRIMARY KEY,
    session_id INTEGER NOT NULL REFERENCES sessions,
    query TEXT NOT NULL
);
-- Одна строка на показанный товар. Пустая выдача не создаёт строк.
CREATE TABLE results (
    search_id INTEGER REFERENCES searches,
    product_id INTEGER NOT NULL,
    PRIMARY KEY (search_id, product_id)
);
CREATE TABLE clicks (
    click_id INTEGER PRIMARY KEY,
    search_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    FOREIGN KEY (search_id, product_id) REFERENCES results
);

INSERT INTO sessions VALUES
    (1,10),(2,11),(3,12),(4,10),(5,13),(6,14),(7,15),(8,16),(9,17);
-- Внутри сессии search_id растёт по порядку запросов.
INSERT INTO searches VALUES
    (1,1,'мобилка'),(2,1,'смартфон'),(3,2,'мобилка'),(4,2,'мобилка'),
    (5,3,'телик'),(6,3,'телевизор'),(7,4,'телик'),
    (8,5,'ноут'),(9,5,'ноутбук'),(10,6,'ноут'),
    (11,7,'смартфон'),(12,8,'чехол'),(13,9,'плеер');
INSERT INTO results VALUES
    (2,101),(2,102),(6,201),(9,301),(11,101),(12,401);
INSERT INTO clicks VALUES
    (1,2,101),(2,2,102),(3,6,201),(4,9,301),(5,12,401);
