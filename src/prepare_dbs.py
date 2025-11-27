import pandas as pd
import sqlite3
from pathlib import Path

DB_DIR = Path("dbs")
DB_DIR.mkdir(exist_ok=True)

def pandas_dtype_to_sql(dtype):
    if pd.api.types.is_integer_dtype(dtype): return "INTEGER"
    if pd.api.types.is_float_dtype(dtype): return "REAL"
    if pd.api.types.is_datetime64_any_dtype(dtype): return "TEXT"
    return "TEXT"

def df_to_sqlite(df, db_path, table_name):
    columns = []
    for c in df.columns:
        col_type = pandas_dtype_to_sql(df[c].dtype)
        safe_col = c.strip().replace(" ","_").replace("-","_")
        columns.append(f'"{safe_col}" {col_type}')
    create_sql = f'CREATE TABLE IF NOT EXISTS "{table_name}" ({",".join(columns)});'
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(f'DROP TABLE IF EXISTS "{table_name}";')
    cur.execute(create_sql)
    conn.commit()
    df.columns = [c.strip().replace(" ","_").replace("-","_") for c in df.columns]
    df.to_sql(table_name, conn, if_exists="append", index=False)
    conn.commit()
    conn.close()
    print(f"Wrote {len(df)} rows to {db_path}/{table_name}")

# Example usage:
# heart_df = pd.read_csv("data/heart.csv")
# df_to_sqlite(heart_df, DB_DIR/"heart_disease.db", "heart_disease")
