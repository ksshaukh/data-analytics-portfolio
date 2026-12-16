SELECT (SELECT SUM(amount_rub) FROM items JOIN orders USING(order_id)
        WHERE paid_at IS NOT NULL)
     - (SELECT SUM(r.amount_rub) FROM refunds AS r JOIN items USING(item_id)
        JOIN orders USING(order_id) WHERE paid_at IS NOT NULL) AS control_net_rub;
