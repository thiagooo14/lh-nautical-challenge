import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(
    host=os.environ.get("DB_HOST", "localhost"),
    port=os.environ.get("DB_PORT", "5432"),
    dbname=os.environ.get("DB_NAME", "lh_nautical"),
    user=os.environ.get("DB_USER", "postgres"),
    password=os.environ.get("DB_PASS")
)

cursor = conn.cursor()

# Consulta todas as tabelas criadas no schema 'public'
cursor.execute("""
    SELECT table_name 
    FROM information_schema.tables 
    WHERE table_schema = 'public' 
    ORDER BY table_name;
""")

tables = cursor.fetchall()

print("=" * 50)
print(f"Tabelas encontradas no banco '{os.environ.get('DB_NAME')}':")
print("=" * 50)

for table in tables:
    table_name = table[0]
    cursor.execute(f'SELECT COUNT(*) FROM "{table_name}"')
    count = cursor.fetchone()[0]
    print(f"- {table_name}: {count} registro(s)")

cursor.close()
conn.close()