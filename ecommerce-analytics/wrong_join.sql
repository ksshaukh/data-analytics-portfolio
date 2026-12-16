-- Ошибка: каждая запись возврата повторяет цену позиции.
SELECT SUM(i.amount_rub - COALESCE(r.amount_rub, 0)) AS naive_net_rub
FROM items AS i
JOIN orders AS o ON o.order_id = i.order_id
LEFT JOIN refunds AS r ON r.item_id = i.item_id
WHERE o.paid_at IS NOT NULL;
