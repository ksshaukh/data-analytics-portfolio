-- Возвраты агрегируем по позиции, чтобы сохранить категории внутри заказа.
WITH refund_totals AS (
    SELECT item_id, SUM(amount_rub) AS refunded
    FROM refunds
    GROUP BY item_id
)
SELECT i.category, SUM(i.amount_rub) AS sales_rub,
       SUM(COALESCE(r.refunded, 0)) AS refunds_rub,
       SUM(i.amount_rub - COALESCE(r.refunded, 0)) AS net_rub
FROM items AS i
JOIN orders AS o ON o.order_id = i.order_id
LEFT JOIN refund_totals AS r ON i.item_id = r.item_id
WHERE o.paid_at IS NOT NULL
GROUP BY i.category;
