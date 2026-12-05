-- Write your query below
SELECT
    u.name as name,
    CASE
        WHEN totals.travelled_distance IS NULL THEN 0
        ELSE totals.travelled_distance
    END AS travelled_distance
FROM users u
LEFT JOIN (
    SELECT
        r.user_id as user_id,
        SUM(distance) as travelled_distance
    FROM rides r
    GROUP BY r.user_id
) totals ON totals.user_id = u.id
ORDER BY travelled_distance DESC, u.name ASC;