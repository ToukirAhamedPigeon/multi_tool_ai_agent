import sqlite3
import pandas as pd
import re

# Simple DB Tool class for any dataset
class DBTool:
    def __init__(self, db_path: str, table_name: str):
        self.db_path = db_path
        self.table = table_name
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        print(f"[DBTool] Initialized: {db_path}, table: {table_name}")

    def _execute(self, sql: str, params: tuple = ()):
        print("[_execute] SQL:", sql)
        try:
            df = pd.read_sql_query(sql, self.conn, params=params)
            return df
        except Exception as e:
            print("[_execute] Query failed:", e)
            return pd.DataFrame()

    def count_where(self, where_clause="1=1"):
        sql = f'SELECT COUNT(*) AS count FROM "{self.table}" WHERE {where_clause};'
        return self._execute(sql)

    def average(self, column: str, where_clause="1=1"):
        if not re.match(r'^[A-Za-z0-9_]+$', column):
            raise ValueError("Invalid column name")
        sql = f'SELECT AVG("{column}") AS avg_{column} FROM "{self.table}" WHERE {where_clause};'
        return self._execute(sql)

    def top_k(self, order_by: str, k: int=5):
        if not re.match(r'^[A-Za-z0-9_]+$', order_by):
            raise ValueError("Invalid column name")
        sql = f'SELECT * FROM "{self.table}" ORDER BY "{order_by}" DESC LIMIT {k};'
        return self._execute(sql)

    def close(self):
        self.conn.close()
        print(f"[DBTool] Connection closed: {self.table}")
