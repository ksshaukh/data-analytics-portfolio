-- После группировки в каждой строке одна поисковая сессия.
WITH per_session AS (
    SELECT s.session_id, MAX(c.click_id IS NOT NULL) AS clicked
    FROM searches AS s
    LEFT JOIN clicks AS c ON c.search_id = s.search_id
    GROUP BY s.session_id
)
SELECT COUNT(*) AS sessions, SUM(clicked) AS clicked,
       ROUND(100.0 * AVG(clicked), 1) AS click_pct
FROM per_session;
