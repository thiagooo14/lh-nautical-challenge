import pandas as pd
import numpy as np

# 1. CARREGAMENTO E UNIFICAÇÃO
products = pd.read_csv('data/raw/products.csv')
variants = pd.read_csv('data/raw/product_variants.csv')
order_items = pd.read_csv('data/raw/order_items.csv')
orders = pd.read_csv('data/raw/orders.csv')

product_target = products[products['name'] == 'Bússola de Bordo 702']

df_merged = (
    product_target
    .merge(variants, left_on='id', right_on='product_id', suffixes=('_prod', '_var'))
    .merge(order_items, left_on='id_var', right_on='product_variant_id')
    .merge(orders, left_on='order_id', right_on='id', suffixes=('_item', '_order'))
)

# 2. AGREGAÇÃO MENSAL
df_merged['placed_at'] = pd.to_datetime(df_merged['placed_at'])
df_merged['ano_mes'] = df_merged['placed_at'].dt.to_period('M')

monthly_sales = (
    df_merged
    .groupby('ano_mes')['quantity']
    .sum()
    .reset_index()
)

full_period = pd.period_range(
    start=monthly_sales['ano_mes'].min(),
    end='2026-03',
    freq='M'
)

monthly_sales = (
    monthly_sales
    .set_index('ano_mes')
    .reindex(full_period, fill_value=0)
    .rename_axis('ano_mes')
    .reset_index()
)

# 3. SEPARAÇÃO TREINO / TESTE
train = monthly_sales[monthly_sales['ano_mes'] <= '2025-12'].copy()
test  = monthly_sales[monthly_sales['ano_mes'] >= '2026-01'].copy()

# 4. BASELINE: MÉDIA MÓVEL DE 3 MESES
monthly_sales['previsao_baseline'] = (
    monthly_sales['quantity']
    .shift(1)
    .rolling(window=3)
    .mean()
)

# 5. AVALIAÇÃO NO Q1 2026
q1_2026 = monthly_sales[monthly_sales['ano_mes'] >= '2026-01'].copy()

q1_2026['erro_absoluto'] = (q1_2026['quantity'] - q1_2026['previsao_baseline']).abs()
mae = q1_2026['erro_absoluto'].mean()

print("=== PREVISÃO BASELINE VS REAL (Q1 2026) ===")
for _, row in q1_2026.iterrows():
    print(f"Mês: {row['ano_mes']} | Real: {row['quantity']:4.0f} unidades | Previsão: {row['previsao_baseline']:6.2f} unidades")

print("-" * 50)
print(f"MAE (Erro Médio Absoluto) do Trimestre: {mae:.2f} unidades")