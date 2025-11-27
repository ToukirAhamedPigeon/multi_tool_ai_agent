import pandas as pd
from pathlib import Path
from db_tools import DBTool
from web_tool import MedicalWebSearchTool
from main_agent import MainAgent
import shutil

# --- Step 1: Paths ---
DATA_DIR = Path("data")
DB_DIR = Path("dbs")
OUTPUT_DIR = Path("output")

DB_DIR.mkdir(exist_ok=True, parents=True)
OUTPUT_DIR.mkdir(exist_ok=True, parents=True)

# --- Step 2: Load CSVs safely ---
def read_csv_safe(path: Path):
    try:
        df = pd.read_csv(path)
    except Exception:
        df = pd.read_csv(path, encoding="latin1")
    print(f"Loaded {path.name}, shape: {df.shape}")
    return df

heart_csv = DATA_DIR / "heart.csv"
cancer_csv = DATA_DIR / "cancer.csv"
diabetes_csv = DATA_DIR / "diabetes.csv"

heart_df = read_csv_safe(heart_csv) if heart_csv.exists() else None
cancer_df = read_csv_safe(cancer_csv) if cancer_csv.exists() else None
diabetes_df = read_csv_safe(diabetes_csv) if diabetes_csv.exists() else None

# --- Step 3: Helper to save df to SQLite ---
def pandas_dtype_to_sql(dtype):
    import pandas as pd
    if pd.api.types.is_integer_dtype(dtype): return "INTEGER"
    if pd.api.types.is_float_dtype(dtype): return "REAL"
    if pd.api.types.is_datetime64_any_dtype(dtype): return "TEXT"
    return "TEXT"

def df_to_sqlite(df, db_path: Path, table_name: str):
    columns = []
    for c in df.columns:
        col_type = pandas_dtype_to_sql(df[c].dtype)
        safe_col = c.strip().replace(" ","_").replace("-","_")
        columns.append(f'"{safe_col}" {col_type}')
    create_sql = f'CREATE TABLE IF NOT EXISTS "{table_name}" ({",".join(columns)});'
    import sqlite3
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

# --- Step 4: Save DBs ---
if heart_df is not None:
    df_to_sqlite(heart_df, DB_DIR/"heart_disease.db", "heart_disease")
if cancer_df is not None:
    df_to_sqlite(cancer_df, DB_DIR/"cancer.db", "cancer")
if diabetes_df is not None:
    df_to_sqlite(diabetes_df, DB_DIR/"diabetes.db", "diabetes")

# --- Step 5: Initialize Agent ---
web_tool = MedicalWebSearchTool()  # optional SerpAPI key here
agent = MainAgent(
    heart_db=str(DB_DIR/"heart_disease.db") if (DB_DIR/"heart_disease.db").exists() else None,
    cancer_db=str(DB_DIR/"cancer.db") if (DB_DIR/"cancer.db").exists() else None,
    diabetes_db=str(DB_DIR/"diabetes.db") if (DB_DIR/"diabetes.db").exists() else None,
    web_tool=web_tool
)

# --- Step 6: Example Evaluation Queries ---
example_queries = [
    "How many patients are in the heart dataset?",
    "What is the average age of diabetes patients?",
    "What are the symptoms of diabetes?",
    "How many rows are in the cancer dataset?",
]

print("\n=== Example Query Evaluation ===\n")
for q in example_queries:
    print(f"Q: {q}")
    res = agent.answer(q)
    print("A:", res)
    print("-"*50)

# --- Step 7: Save DBs to output/ for download ---
for db_file in DB_DIR.glob("*.db"):
    dest = OUTPUT_DIR / db_file.name
    shutil.copy(db_file, dest)
    print(f"Copied {db_file.name} -> {dest}")

print("\nAll DBs saved to 'output/' folder. Agent evaluation completed.")

# --- Step 8: Close Agent ---
agent.close()
