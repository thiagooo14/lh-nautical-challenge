WITH date_bounds AS (
  SELECT
    MIN(placed_at::date) AS min_date,
    MAX(placed_at::date) AS max_date
  FROM "orders"
  WHERE "channel" = 'pos'
),

date_dimension AS (
  SELECT
    generate_series(min_date, max_date, '1 day'::interval)::date AS data
  FROM date_bounds
),

calendar AS (
  SELECT
    data,
      EXTRACT(ISODOW FROM data) AS numero_dia_semana,
      CASE EXTRACT(ISODOW FROM data)
        WHEN 1 THEN 'Segunda-feira'
        WHEN 2 THEN 'Terça-feira'
        WHEN 3 THEN 'Quarta-feira'
        WHEN 4 THEN 'Quinta-feira'
        WHEN 5 THEN 'Sexta-feira'
        WHEN 6 THEN 'Sábado'
        WHEN 7 THEN 'Domingo'
    END AS dia_semana
    FROM date_dimension
),

daily_sales AS (
  SELECT
    placed_at::date AS data,
    SUM("total") AS total_venda
  FROM "orders"
  WHERE "channel" = 'pos'
  GROUP BY placed_at::date
)

SELECT
  c.numero_dia_semana,
  c.dia_semana,
  COUNT(c.data) AS dias_no_calendario,
  COUNT(CASE WHEN s.data IS NULL THEN 1 END) AS dias_sem_venda,
  ROUND(AVG(COALESCE(s.total_venda, 0)), 2) AS media_vendas_diarias
FROM calendar c
LEFT JOIN daily_sales s ON c.data = s.data
GROUP BY
  c.numero_dia_semana,
  c.dia_semana
ORDER BY 
  media_vendas_diarias ASC;