-- Write your query below
SELECT
    seller_name
FROM seller s
WHERE NOT EXISTS (
    SELECT 1 FROM orders o WHERE o.seller_id = s.seller_id AND sale_date >= '2020-01-01'::Date AND sale_date < '2021-01-01'::Date
)
ORDER BY seller_name ASC;