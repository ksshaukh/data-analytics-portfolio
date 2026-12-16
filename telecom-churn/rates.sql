-- Сравниваем тарифы только на обучающей выборке.
WITH train AS (SELECT * FROM clients WHERE id < 4000)
SELECT plan, 'все' AS segment, COUNT(*) AS clients,
       ROUND(100.0 * AVG(churn), 1) AS churn_pct
FROM train GROUP BY plan
UNION ALL
SELECT plan, CASE WHEN is_new THEN 'новые' ELSE 'постоянные' END,
       COUNT(*), ROUND(100.0 * AVG(churn), 1)
FROM train GROUP BY plan, is_new;
