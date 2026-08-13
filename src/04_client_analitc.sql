WITH customer_orders AS (
    SELECT 
        "customer_id",
        SUM("total") AS faturamento_total,
        COUNT("id") AS frequencia,
        ROUND(SUM("total") / COUNT("id"), 2) AS ticket_medio
    FROM "orders"
    GROUP BY "customer_id"
),

customer_categories AS (
    SELECT 
        o."customer_id",
        COUNT(DISTINCT p."category_id") AS diversidade_categorias
    FROM "orders" o
    JOIN "order_items" oi ON o."id" = oi."order_id"
    JOIN "product_variants" pv ON oi."product_variant_id" = pv."id"
    JOIN "products" p ON pv."product_id" = p."id"
    GROUP BY o."customer_id"
    HAVING COUNT(DISTINCT p."category_id") >= 13
)
SELECT 
  co."customer_id",
  co.faturamento_total,
  co.frequencia,
  co.ticket_medio,
  cc.diversidade_categorias
FROM customer_categories cc
JOIN customer_orders co ON cc."customer_id" = co."customer_id"
ORDER BY 
  co.ticket_medio DESC, 
  co."customer_id" ASC
LIMIT 10;

WITH customer_orders AS (
  SELECT
    "customer_id",
    SUM("total") AS faturamento_total,
    COUNT("id") AS frequencia,
    (SUM("total") / COUNT( "id")) AS ticket_medio
  FROM "orders" 
  GROUP BY "customer_id"
),

customer_categories AS (
  SELECT
    o."customer_id",
    COUNT(DISTINCT p."category_id") AS diversidade_categorias
  FROM "orders" o
  JOIN "order_items" oi ON o."id" = oi."order_id"
  JOIN "product_variants" pv ON oi."product_variant_id" = pv."id"
  JOIN "products" p ON pv."product_id" = p."id"
  GROUP BY o."customer_id"
  HAVING COUNT(DISTINCT p."category_id") >= 13
),

top_10 AS (
  SELECT
    co."customer_id",
    co.faturamento_total,
    co.frequencia,
    co.ticket_medio,
    cc.diversidade_categorias
  FROM customer_categories cc
  JOIN customer_orders co ON cc."customer_id" = co."customer_id"
  ORDER BY
    co.ticket_medio DESC,
    co."customer_id" ASC
  LIMIT 10
)

SELECT
  c."id" AS category_id,
  c."name" AS category_name,
  SUM(oi."quantity") AS total_quantidade_vendida
FROM "orders" o
JOIN "order_items" oi ON o."id" = oi."order_id"
JOIN "product_variants" pv ON oi."product_variant_id" = pv."id"
JOIN "products" p ON pv."product_id" = p."id"
JOIN "categories" c ON p."category_id" = c."id"
WHERE o."customer_id" IN (SELECT "customer_id" FROM top_10)
GROUP BY c."id", c."name"
ORDER BY total_quantidade_vendida DESC, c."id" ASC
LIMIT 10;