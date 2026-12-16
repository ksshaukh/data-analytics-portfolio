-- Продажи и возвраты считаем отдельно, чтобы не повторять стоимость позиции.
WITH paid_items AS (
    SELECT item_id, amount_rub
    FROM items
    JOIN orders USING (order_id)
    WHERE paid_at IS NOT NULL
)
SELECT
    (SELECT SUM(amount_rub) FROM paid_items)
    - (SELECT COALESCE(SUM(amount_rub), 0) FROM refunds
       WHERE item_id IN (SELECT item_id FROM paid_items)) AS control_net_rub;
