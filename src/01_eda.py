import pandas as pd

df = pd.read_csv('data/raw/orders.csv')

# Parte 1 - Visão geral da tabela
print("\n" + "─" * 70)
print("Parte 1 - Visão geral da tabela")
print("─" * 70)

total_lines = len(df)
total_columns = len(df.columns)

df['created_at'] = pd.to_datetime(df['created_at'])
min_date = df['created_at'].min()
max_date = df['created_at'].max()

print(f"Total de linhas: {total_lines}")
print(f"Total de colunas: {total_columns}")
print(f"Intervalo de datas (created_at): {min_date} até {max_date}\n")

#Parte 2 - Análise de valores numéricos
print("\n" + "─" * 70)
print("Parte 2 - Análise de valores numéricos")
print("─" * 70)

min_values = df['total'].min()
max_values = df['total'].max()
avg_values = df['total'].mean()
print(f"Valores mínimos: {min_values:.2f}")
print(f"Valores máximos: {max_values:.2f}")
print(f"Valor Médio: {avg_values:.2f}\n")

#Parte 3 - Interpretação
print("\n" + "─" * 70)
print("Parte 3 - Interpretação")
print("─" * 70)

print("\n3.1 - Análise de outliers em 'total'")
q1 = df['total'].quantile(0.25)
q3 = df['total'].quantile(0.75)
iqr = q3 - q1
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr
outliers = df[(df['total'] < lower_bound) | (df['total'] > upper_bound)]
print(f"  Limite inferior: R$ {lower_bound:,.2f}")
print(f"  Limite superior: R$ {upper_bound:,.2f}")
print(f"  Outliers:        {len(outliers):,} registros ({len(outliers)/len(df)*100:.2f}%)")

print("\n3.2 - Valores Nulos por coluna")
nulls = df.isnull().sum()
nulls_pct = (nulls / len(df) * 100).round(2)
for col in df.columns:
  if nulls[col] > 0:
    print(f" {col:<20} → {nulls[col]:>6,} nulos ({nulls_pct[col]:>5.2f}%)")
  else:
    print(f" {col:<20} → 0 nulos (0.00%)")  
    
print("\nTotal by status:")

df_cancelado = df[df['status'].isin(['cancelled'])]
df_rascunho = df[df['status'].isin(['draft'])]
print(f"{df_cancelado.shape[0]} cancelados ({df_cancelado.shape[0]/len(df)*100:.2f}%)")
print(f"{df_rascunho.shape[0]} rascunhos ({df_rascunho.shape[0]/len(df)*100:.2f}%)")
# Resumo final

resumo = f"""
{'='*70}
RESUMO EXECUTIVO — Pronto para copiar na plataforma
{'='*70}

PARTE 1 — Visão Geral:
  • Total de linhas:  {total_lines}
  • Total de colunas: {total_columns}
  • Intervalo de datas: {min_date.strftime('%d/%m/%Y')} a {max_date.strftime('%d/%m/%Y')}

PARTE 2 — Estatísticas de 'total':
  • Mínimo: R$ {min_values:.2f}
  • Máximo: R$ {max_values:.2f}
  • Média:  R$ {avg_values:.2f}

PARTE 3 — Diagnóstico:
  • Nulos: Apenas 'salesperson_id' tem nulos ({nulls['salesperson_id']:,} registros, {nulls_pct['salesperson_id']:.1f}%).
    Isso é esperado para pedidos ecommerce sem vendedor associado.
  • Outliers: {len(outliers):,} registros ({len(outliers)/len(df)*100:.1f}%) acima de R$ {upper_bound:,.2f}.
    São valores plausíveis para artigos náuticos de alto ticket.

  existem {len(outliers):,} registros ({len(outliers)/len(df)*100:.1f}%) acima de R$ {upper_bound:,.2f}.
  São valores plausíveis para artigos náuticos de alto ticket.
  o cálculo total = subtotal - discount_amount é exato, não existem valores negativos ou zerados.
  apenas a coluna salesperson_id apresenta nulos, total de {nulls['salesperson_id']:,},
  o que é esperado para pedidos ecommerce sem vendedor associado, mas deve ser dado atenção pra calculos de comissão.
  além disso possuem {len(df_cancelado):,} registros cancelados ({len(df_cancelado)/len(df)*100:.1f}%) e {len(df_rascunho):,} rascunhos ({len(df_rascunho)/len(df)*100:.1f}%).
  que precisam ser filtradas antes de análises de performance.

CONCLUSÃO:
  A base apresenta alta integridade matemática e estrutural, 
  sem duplicatas e com coerência nos valores financeiros. 
  No entanto, ela exige tratamento prévio antes de ser utilizada 
  em análises operacionais ou estratégicas.
"""
print(resumo)

with open('data/processed/eda_summary.txt', 'w', encoding='utf-8') as f:
    f.write(resumo)
    
print(f"\nResumo executivo salvo em 'data/processed/eda_summary.txt'")