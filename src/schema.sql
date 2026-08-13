--======================================================================
-- SCHEMA GERADO AUTOMATICAMENTE VIA INFERÊNCIA DE DADOS
-- Banco: PostgreSQL
--======================================================================

-- ------------------------------------------------------------------------------
-- Tabela: addresses
-- Origem: addresses.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS addresses (
    "id" INTEGER,
    "customer_id" INTEGER,
    "address_type" VARCHAR(19),
    "postal_code" VARCHAR(20),
    "street" VARCHAR(45),
    "number" INTEGER,
    "complement" VARCHAR(20),
    "district" VARCHAR(43),
    "city" VARCHAR(35),
    "state" VARCHAR(12),
    "country" VARCHAR(12),
    "is_primary" BOOLEAN,
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: attributes
-- Origem: attributes.csv
-- Linhas amostradas para inferência: 8
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS attributes (
    "id" INTEGER,
    "name" VARCHAR(20),
    "data_type" VARCHAR(17),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: brands
-- Origem: brands.csv
-- Linhas amostradas para inferência: 12
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS brands (
    "id" INTEGER,
    "name" VARCHAR(24),
    "country" VARCHAR(12),
    "is_active" BOOLEAN,
    "created_at" VARCHAR(29),
    "updated_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: categories
-- Origem: categories.csv
-- Linhas amostradas para inferência: 14
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS categories (
    "id" INTEGER,
    "name" VARCHAR(30),
    "slug" VARCHAR(30),
    "parent_category_id" INTEGER,
    "is_active" BOOLEAN,
    "created_at" VARCHAR(29),
    "updated_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: customers
-- Origem: customers.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS customers (
    "id" INTEGER,
    "person_type" VARCHAR(12),
    "legal_name" VARCHAR(41),
    "trade_name" VARCHAR(37),
    "tax_id" VARCHAR(24),
    "state_registration" VARCHAR(20),
    "email" VARCHAR(57),
    "phone" VARCHAR(24),
    "is_active" BOOLEAN,
    "created_at" VARCHAR(29),
    "updated_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: employees
-- Origem: employees.csv
-- Linhas amostradas para inferência: 15
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS employees (
    "id" INTEGER,
    "full_name" VARCHAR(35),
    "cpf" BIGINT,
    "email" VARCHAR(56),
    "role" VARCHAR(21),
    "primary_location_id" INTEGER,
    "hire_date" VARCHAR(20),
    "termination_date" VARCHAR(20),
    "is_active" BOOLEAN,
    "created_at" VARCHAR(29),
    "updated_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: fiscal_invoices
-- Origem: fiscal_invoices.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS fiscal_invoices (
    "id" INTEGER,
    "order_id" INTEGER,
    "nfe_number" VARCHAR(22),
    "nfe_access_key" VARCHAR(54),
    "series" VARCHAR(20),
    "issued_at" VARCHAR(29),
    "status" VARCHAR(20),
    "total_amount" NUMERIC(18,2),
    "xml_storage_uri" VARCHAR(79),
    "created_at" VARCHAR(29),
    "updated_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: goods_receipt_items
-- Origem: goods_receipt_items.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS goods_receipt_items (
    "id" INTEGER,
    "goods_receipt_id" INTEGER,
    "purchase_order_item_id" INTEGER,
    "quantity_received" NUMERIC(18,2),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: goods_receipts
-- Origem: goods_receipts.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS goods_receipts (
    "id" INTEGER,
    "purchase_order_id" INTEGER,
    "received_by_employee_id" INTEGER,
    "received_at" VARCHAR(29),
    "notes" VARCHAR(25),
    "created_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: locations
-- Origem: locations.csv
-- Linhas amostradas para inferência: 6
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS locations (
    "id" INTEGER,
    "name" VARCHAR(26),
    "location_type" VARCHAR(19),
    "postal_code" VARCHAR(20),
    "street" VARCHAR(34),
    "number" INTEGER,
    "complement" VARCHAR(20),
    "district" VARCHAR(37),
    "city" VARCHAR(28),
    "state" VARCHAR(12),
    "country" VARCHAR(12),
    "is_active" BOOLEAN,
    "created_at" VARCHAR(29),
    "updated_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: order_items
-- Origem: order_items.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS order_items (
    "id" INTEGER,
    "order_id" INTEGER,
    "product_variant_id" INTEGER,
    "quantity" INTEGER,
    "unit_price" NUMERIC(18,2),
    "icms_rate" NUMERIC(18,2),
    "ipi_rate" NUMERIC(18,2),
    "line_total" NUMERIC(18,2),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: orders
-- Origem: orders.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS orders (
    "id" INTEGER,
    "order_number" VARCHAR(20),
    "channel" VARCHAR(19),
    "customer_id" INTEGER,
    "salesperson_id" INTEGER,
    "location_id" INTEGER,
    "status" VARCHAR(19),
    "subtotal" NUMERIC(18,2),
    "discount_amount" NUMERIC(18,2),
    "total" NUMERIC(18,2),
    "placed_at" VARCHAR(29),
    "created_at" VARCHAR(29),
    "updated_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: payments
-- Origem: payments.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS payments (
    "id" INTEGER,
    "order_id" INTEGER,
    "method" VARCHAR(23),
    "installments" INTEGER,
    "amount" NUMERIC(18,2),
    "status" VARCHAR(18),
    "paid_at" VARCHAR(29),
    "created_at" VARCHAR(29),
    "updated_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: product_suppliers
-- Origem: product_suppliers.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS product_suppliers (
    "product_variant_id" INTEGER,
    "supplier_id" INTEGER,
    "supplier_sku" VARCHAR(23),
    "last_quoted_cost" NUMERIC(18,2),
    "lead_time_days" INTEGER,
    "is_preferred" BOOLEAN,
    "created_at" VARCHAR(29),
    "updated_at" VARCHAR(29)
);

-- ------------------------------------------------------------------------------
-- Tabela: product_variants
-- Origem: product_variants.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS product_variants (
    "id" INTEGER,
    "product_id" INTEGER,
    "sku" VARCHAR(20),
    "barcode_ean" VARCHAR(23),
    "sale_price" NUMERIC(18,2),
    "cost_price" NUMERIC(18,2),
    "weight_kg" NUMERIC(18,2),
    "icms_rate" NUMERIC(18,2),
    "ipi_rate" NUMERIC(18,2),
    "is_active" BOOLEAN,
    "created_at" VARCHAR(29),
    "updated_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: products
-- Origem: products.csv
-- Linhas amostradas para inferência: 500
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS products (
    "id" INTEGER,
    "name" VARCHAR(33),
    "description" VARCHAR(58),
    "brand_id" INTEGER,
    "category_id" INTEGER,
    "ncm_code" INTEGER,
    "unit_of_measure" VARCHAR(12),
    "is_active" BOOLEAN,
    "created_at" VARCHAR(29),
    "updated_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: purchase_order_items
-- Origem: purchase_order_items.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS purchase_order_items (
    "id" INTEGER,
    "purchase_order_id" INTEGER,
    "product_variant_id" INTEGER,
    "quantity_ordered" INTEGER,
    "unit_cost" NUMERIC(18,2),
    "line_total" NUMERIC(18,2),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: purchase_orders
-- Origem: purchase_orders.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS purchase_orders (
    "id" INTEGER,
    "po_number" VARCHAR(20),
    "supplier_id" INTEGER,
    "buyer_id" INTEGER,
    "destination_location_id" INTEGER,
    "status" VARCHAR(28),
    "currency" VARCHAR(13),
    "subtotal" NUMERIC(18,2),
    "total" NUMERIC(18,2),
    "placed_at" VARCHAR(29),
    "expected_delivery_at" VARCHAR(20),
    "created_at" VARCHAR(29),
    "updated_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: return_items
-- Origem: return_items.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS return_items (
    "id" INTEGER,
    "return_id" INTEGER,
    "order_item_id" INTEGER,
    "quantity" NUMERIC(18,2),
    "action" VARCHAR(18),
    "exchange_variant_id" INTEGER,
    "unit_refund_amount" NUMERIC(18,2),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: returns
-- Origem: returns.csv
-- Linhas amostradas para inferência: 980
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS returns (
    "id" INTEGER,
    "return_number" VARCHAR(20),
    "order_id" INTEGER,
    "customer_id" INTEGER,
    "received_at_location_id" INTEGER,
    "status" VARCHAR(19),
    "reason" VARCHAR(43),
    "total_refund_amount" NUMERIC(18,2),
    "created_at" VARCHAR(29),
    "updated_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: stock_levels
-- Origem: stock_levels.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS stock_levels (
    "product_variant_id" INTEGER,
    "location_id" INTEGER,
    "quantity_on_hand" NUMERIC(18,2),
    "reorder_point" VARCHAR(255),
    "updated_at" VARCHAR(29)
);

-- ------------------------------------------------------------------------------
-- Tabela: stock_movements
-- Origem: stock_movements.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS stock_movements (
    "id" INTEGER,
    "product_variant_id" INTEGER,
    "location_id" INTEGER,
    "movement_type" VARCHAR(21),
    "quantity" NUMERIC(18,2),
    "reference_table" VARCHAR(255),
    "reference_id" VARCHAR(255),
    "employee_id" VARCHAR(255),
    "notes" VARCHAR(44),
    "occurred_at" VARCHAR(29),
    "created_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: suppliers
-- Origem: suppliers.csv
-- Linhas amostradas para inferência: 25
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS suppliers (
    "id" INTEGER,
    "legal_name" VARCHAR(40),
    "trade_name" VARCHAR(21),
    "country" VARCHAR(12),
    "tax_id" VARCHAR(24),
    "tax_id_type" VARCHAR(14),
    "email" VARCHAR(40),
    "phone" VARCHAR(23),
    "contact_name" VARCHAR(37),
    "is_active" BOOLEAN,
    "created_at" VARCHAR(29),
    "updated_at" VARCHAR(29),
    PRIMARY KEY ("id")
);

-- ------------------------------------------------------------------------------
-- Tabela: variant_attribute_values
-- Origem: variant_attribute_values.csv
-- Linhas amostradas para inferência: 1000
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS variant_attribute_values (
    "product_variant_id" INTEGER,
    "attribute_id" INTEGER,
    "value" VARCHAR(24)
);
