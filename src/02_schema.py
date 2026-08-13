import csv
import glob
import os
import re
from datetime import datetime

RAW_DIR = os.path.join("data", "raw")
OUTPUT_FILE = os.path.join("src", "schema.sql")
SAMPLE_SIZE = 1000

PG_INT_MIN = -2147483648
PG_INT_MAX = 2147483647

PG_BIGINT_MIN = -9223372036854775808
PG_BIGINT_MAX = 9223372036854775807

FORMATTED_TEXT_REGEX = re.compile(r"[\s\(\)\-\/\.\+]")

# FUNÇÕES DE INFERÊNCIA DE TIPO
def has_leading_zero(val_str: str) -> bool:
    s = val_str.strip()
    return len(s) > 1 and s.startswith("0") and s.isdigit()

def is_integer(value: str) -> bool:
    if value is None or value.strip() == "":
        return False
    try:
        int(value.strip())
        return True
    except ValueError:
        return False


def is_float(value: str) -> bool:
    if value is None or value.strip() == "":
        return False
    try:
        float(value.strip())
        return True
    except ValueError:
        return False


def is_boolean(value: str) -> bool:
    if value is None:
        return False
    return value.strip().lower() in ["true", "false", "1", "0", "yes", "no"]


def is_timestamp(value: str) -> bool:
    if not value or not isinstance(value, str):
        return False
    val = value.strip()
    try:
        datetime.fromisoformat(val)
        return len(val) > 10
    except ValueError:
        return False


def is_date(value: str) -> bool:
    if not value or not isinstance(value, str):
        return False
    val = value.strip()
    if len(val) != 10:
        return False
    try:
        datetime.strptime(val, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def infer_column_type(values: list) -> str:
    non_null_values = [v.strip() for v in values if v is not None and v.strip() != ""]

    if not non_null_values:
        return "VARCHAR(255)"

    if any(has_leading_zero(v) for v in non_null_values):
        max_len = max(len(v) for v in non_null_values)
        return f"VARCHAR({max(max_len + 10, 20)})"

    if any(FORMATTED_TEXT_REGEX.search(v) for v in non_null_values if not is_float(v)):
        max_len = max(len(v) for v in non_null_values)
        return f"VARCHAR({max(max_len + 10, 20)})"

    all_boolean = all(is_boolean(v) for v in non_null_values)
    all_timestamp = all(is_timestamp(v) for v in non_null_values)
    all_date = all(is_date(v) for v in non_null_values)
    all_integer = all(is_integer(v) for v in non_null_values)
    all_decimal = all(is_float(v) for v in non_null_values)

    if all_boolean:
        return "BOOLEAN"
    if all_timestamp:
        return "TIMESTAMP"
    if all_date:
        return "DATE"

    if all_integer:
        int_values = [int(v) for v in non_null_values]
        min_val, max_val = min(int_values), max(int_values)

        if PG_INT_MIN <= min_val and max_val <= PG_INT_MAX:
            return "INTEGER"
        elif PG_BIGINT_MIN <= min_val and max_val <= PG_BIGINT_MAX:
            return "BIGINT"
        else:
            max_len = max(len(v) for v in non_null_values)
            return f"VARCHAR({max_len + 10})"

    if all_decimal:
        return "NUMERIC(18,2)"

    max_len = max(len(v) for v in non_null_values)
    if max_len <= 50:
        return f"VARCHAR({max_len + 10})"
    elif max_len <= 255:
        return "VARCHAR(255)"
    elif max_len <= 1000:
        return "VARCHAR(1000)"
    else:
        return "TEXT"

# FUNÇÃO PRINCIPAL: LER CSV E GERAR DDL
def generate_schema(
    raw_dir: str, output_file: str, sample_size: int = 1000
) -> None:

    csv_files = sorted(glob.glob(os.path.join(raw_dir, "*.csv")))

    if not csv_files:
        print(f"Nenhum arquivo CSV encontrado em {raw_dir}.")
        return

    ddl_statements = []
    ddl_statements.append("--" + "=" * 70)
    ddl_statements.append("-- SCHEMA GERADO AUTOMATICAMENTE VIA INFERÊNCIA DE DADOS")
    ddl_statements.append("-- Banco: PostgreSQL")
    ddl_statements.append("--" + "=" * 70)
    ddl_statements.append("")

    for csv_path in csv_files:
        file_name = os.path.basename(csv_path)
        table_name = os.path.splitext(file_name)[0]

        print(f"Analisando: {file_name} -> Tabela: `{table_name}`")

        with open(csv_path, "r", encoding="utf-8", newline="") as f:
            reader = csv.reader(f)
            try:
                header = next(reader)
            except StopIteration:
                print(f"Arquivo {file_name} está vazio. Pulando.")
                continue

            column_samples = {col: [] for col in header}
            row_count = 0
            for row in reader:
                if row_count >= sample_size:
                    break
                for i, col_name in enumerate(header):
                    if i < len(row):
                        column_samples[col_name].append(row[i])
                    else:
                        column_samples[col_name].append("")
                row_count += 1

        columns_ddl = []
        for col_name in header:
            samples = column_samples[col_name]
            pg_type = infer_column_type(samples)
            columns_ddl.append(f'    "{col_name}" {pg_type}')

        id_col = next((c for c in header if c.lower() == "id"), None)
        if id_col:
            columns_ddl.append(f'    PRIMARY KEY ("{id_col}")')

        columns_str = ",\n".join(columns_ddl)

        ddl = f"""-- ------------------------------------------------------------------------------
-- Tabela: {table_name}
-- Origem: {file_name}
-- Linhas amostradas para inferência: {row_count}
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS {table_name} (
{columns_str}
);
"""
        ddl_statements.append(ddl)

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(ddl_statements))

    print(f"\n✅ Schema gerado com sucesso: {os.path.abspath(output_file)}")

# EXECUÇÃO
if __name__ == "__main__":
    generate_schema(RAW_DIR, OUTPUT_FILE, SAMPLE_SIZE)