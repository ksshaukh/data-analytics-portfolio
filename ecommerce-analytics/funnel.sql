-- Одна строка checkout соответствует одному начатому оформлению.
-- LEFT JOIN сохраняет тех, кто закрыл форму до создания заказа.
SELECT c.device, COUNT(*) AS started, SUM(c.submitted) AS submitted,
       COUNT(o.paid_at) AS paid,
       ROUND(100.0 * COUNT(o.paid_at) / COUNT(*), 1) AS paid_pct
FROM checkout AS c
LEFT JOIN orders AS o ON c.session_id = o.session_id
GROUP BY c.device;
