SELECT
COUNT(*) AS total_lines_quantity,
MIN(created_at) AS min_date,
MAX(created_at) AS max_date,
MIN(total) AS min_value,
MAX(total) AS max_value,
ROUND(AVG(total), 2) AS avg_value
FROM orders;