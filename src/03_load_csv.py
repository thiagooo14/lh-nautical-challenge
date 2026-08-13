import os
import csv
import psycopg2
from psycopg2.extras import execute_values
from dotenv import load_dotenv

load_dotenv()

# Configurações do banco de dados
RAW_DIR = os.environ.get("RAW_DIR", "data/raw")
DB_HOST = os.environ.get("DB_HOST")
DB_PORT = os.environ.get("DB_PORT")
DB_NAME = os.environ.get("DB_NAME")
DB_USER = os.environ.get("DB_USER")
DB_PASS = os.environ.get("DB_PASS")
BATCH_SIZE = int(os.environ.get("BATCH_SIZE", 1000))

def validate_config():
  required = {
    "DB_HOST": DB_HOST,
    "DB_NAME": DB_NAME,
    "DB_USER": DB_USER,
    "DB_PASS": DB_PASS
  }
  missing = [key for key, value in required.items() if not value]
  if missing:
    print("=" * 70)
    print("ERRO: Configuração incompleta. Por favor, verifique o arquivo .env.")
    for key in missing:
      print(f"  - {key}")
    print("=" * 70)
    exit(1)

# Função para carregar dados CSV para o banco de dados
def get_csv_files(directory):
  files = []
  for fname in os.listdir(directory):
    if fname.lower().endswith(".csv"):
      files.append(fname)
  files.sort()
  return files

def get_table_name(csv_filename):
  return os.path.splitext(csv_filename)[0]

def read_csv_data(filepath):
  with open(filepath, "r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    try:
      headers = next(reader)
    except StopIteration:
      return [], []
    rows = [row for row in reader]
  return headers, rows

def load_csv_to_postgres(conn, csv_path, table_name):
    headers, rows = read_csv_data(csv_path)
    if not headers or not rows:
        print(f"Arquivo {csv_path} está vazio ou sem dados. Pulando.")
        return 0

    cursor = conn.cursor()
    try:
        processed_rows = []
        for row in rows:
            processed = [None if v is None or v.strip() == "" else v for v in row]
            processed_rows.append(processed)

        columns = ", ".join(['"' + header + '"' for header in headers])
        template = "(" + ", ".join(["%s"] * len(headers)) + ")"
        query = f'INSERT INTO "{table_name}" ({columns}) VALUES %s'

        execute_values(cursor, query, processed_rows, template=template, page_size=BATCH_SIZE)
        conn.commit()
        loaded = len(processed_rows)
        print(f"    -> {loaded} linhas carregadas.")
        return loaded
    except Exception as e:
        conn.rollback()
        print(f"Erro ao carregar dados para a tabela {table_name}: {e}")
        return 0
    finally:
        cursor.close()

def main():
  print("=" * 70)
  print("Carregamento de CSVs para PostgreSQL (v2)")
  print("=" * 70)
  
  validate_config()
  
  print("\n[1/3] Conectando ao PostgreSQL...")
  conn = psycopg2.connect(
    host=DB_HOST,
    port=DB_PORT,
    dbname=DB_NAME,
    user=DB_USER,
    password=DB_PASS
  )
  print("    Conectado com sucesso!")

  print(f"\n[2/3] localizando arquivos CSV no diretório '{RAW_DIR}'...")
  csv_files = get_csv_files(RAW_DIR)
  print(f"    {len(csv_files)} arquivos CSV encontrados.")
  
  print("\n[3/3] Iniciando o carregamento dos dados...")
  total_linhas = 0
  total_tabelas = 0
  
  for fname in csv_files:
    csv_path = os.path.join(RAW_DIR, fname)
    table_name = get_table_name(fname)
    print(f"\nCarregando '{fname}' para a tabela '{table_name}'...")
    linhas = load_csv_to_postgres(conn, csv_path, table_name)
    total_linhas += linhas
    total_tabelas += 1
    
  conn.close()
  
  print("\n" + "=" * 70)
  print(f"Carregamento concluído: {total_linhas} linhas em {total_tabelas} tabelas.")
  print("=" * 70)
  
if __name__ == "__main__":
  main()