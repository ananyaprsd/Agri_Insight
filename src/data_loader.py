import sqlite3
import pandas as pd
import os

DB = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'samarth.db')

def get_table(table_name):
    conn = sqlite3.connect(DB)
    df = pd.read_sql(f"SELECT * FROM {table_name}", conn)
    conn.close()
    return df
