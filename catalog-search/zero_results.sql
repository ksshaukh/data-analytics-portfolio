SELECT s.query, COUNT(*) AS attempts, COUNT(DISTINCT s.session_id) AS sessions
FROM searches AS s
WHERE NOT EXISTS (
    SELECT 1 FROM results AS r WHERE r.search_id = s.search_id
)
GROUP BY s.query
-- Повторный ввод в одной сессии не делает запрос частым.
HAVING COUNT(DISTINCT s.session_id) >= 2
ORDER BY sessions DESC, attempts DESC, s.query;
