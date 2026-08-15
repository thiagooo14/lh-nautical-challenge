import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# 1. CARREGAMENTO DOS DATASETS
products = pd.read_csv('data/raw/products.csv').rename(columns={'id': 'product_id'})
variants = pd.read_csv('data/raw/product_variants.csv').rename(columns={'id': 'variant_id', 'product_id': 'product_id_ref'})
order_items = pd.read_csv('data/raw/order_items.csv').rename(columns={'id': 'order_item_id'})
orders = pd.read_csv('data/raw/orders.csv').rename(columns={'id': 'order_id'})

print("Produtos carregados:", products.shape)
print("Variantes carregadas:", variants.shape)
print("Itens de pedido carregados:", order_items.shape)
print("Pedidos carregados:", orders.shape)

# 2. UNIFICAÇÃO: customer_id × product_id
df = order_items.merge(
    variants[['variant_id', 'product_id_ref']],
    left_on='product_variant_id',
    right_on='variant_id',
    how='left'
)

df = df.merge(
    orders[['order_id', 'customer_id']],
    on='order_id',
    how='left'
)

df = df.merge(
    products[['product_id', 'name']],
    left_on='product_id_ref',
    right_on='product_id',
    how='left'
)

df = df.dropna(subset=['customer_id', 'product_id', 'name'])
df['customer_id'] = df['customer_id'].astype(int)
df['product_id'] = df['product_id'].astype(int)

print(f"\nTotal de registros após merge: {len(df)}")
print(f"Clientes únicos: {df['customer_id'].nunique()}")
print(f"Produtos únicos: {df['product_id'].nunique()}")

# 3. MATRIZ DE INTERAÇÃO USUÁRIO × PRODUTO (BINÁRIA)
interaction = df.groupby(['customer_id', 'product_id']).size().reset_index(name='comprou')
interaction['comprou'] = 1

user_product_matrix = interaction.pivot(
    index='customer_id',
    columns='product_id',
    values='comprou'
).fillna(0)

print(f"\nMatriz Usuário × Produto: {user_product_matrix.shape}")

# 4. MATRIZ PRODUTO × USUÁRIO (transposta para similaridade entre produtos)
product_user_matrix = user_product_matrix.T
print(f"Matriz Produto × Usuário: {product_user_matrix.shape}")

# 5. CÁLCULO DA SIMILARIDADE DE COSSENO
similarity_matrix = cosine_similarity(product_user_matrix)
similarity_df = pd.DataFrame(
    similarity_matrix,
    index=product_user_matrix.index,
    columns=product_user_matrix.index
)

print(f"Matriz de Similaridade: {similarity_df.shape}")

# 6. IDENTIFICA O "MOTOR DE POPA 1949"
motor_info = products[products['name'] == 'Motor de Popa 1949']

if motor_info.empty:
    print("\n⚠️ 'Motor de Popa 1949' não encontrado. Buscando nomes similares...")
    similares = products[products['name'].str.contains('Motor|Popa', case=False, na=False)]
    print(similares[['product_id', 'name']].to_string(index=False))
else:
    motor_id = int(motor_info.iloc[0]['product_id'])
    print(f"\n✅ 'Motor de Popa 1949' encontrado: product_id = {motor_id}")

    similar_products = similarity_df[motor_id].drop(index=motor_id)
    top5 = similar_products.sort_values(ascending=False).head(5)

    print("\n" + "=" * 60)
    print("🏆 TOP 5 PRODUTOS MAIS SIMILARES AO 'MOTOR DE POPA 1949'")
    print("=" * 60)

    ranking = []
    for rank, (prod_id, score) in enumerate(top5.items(), start=1):
        prod_name = products[products['product_id'] == prod_id]['name'].values[0]
        ranking.append({
            'rank': rank,
            'product_id': prod_id,
            'product_name': prod_name,
            'cosine_similarity': round(score, 4)
        })

    df_ranking = pd.DataFrame(ranking)
    print("Resumo em tabela:")
    print(df_ranking.to_string(index=False))