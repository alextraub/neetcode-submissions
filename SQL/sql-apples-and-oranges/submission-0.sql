-- Write your query below
WITH day_sales AS (
    SELECT
        sale_date,
        fruit,
        sold_num
    FROM sales
    GROUP BY sale_date, fruit
)

SELECT DISTINCT ON (s.sale_date)
    s.sale_date AS sale_date,
    COALESCE(a.sold_num, 0) - COALESCE(o.sold_num, 0) AS diff
FROM sales s
LEFT JOIN day_sales a ON a.sale_date = s.sale_date AND a.fruit = 'apples'
LEFT JOIN day_sales o ON o.sale_date = s.sale_date AND o.fruit = 'oranges'
ORDER BY s.sale_date;