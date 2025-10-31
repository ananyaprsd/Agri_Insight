import pandas as pd
import sqlite3
import os

# Use the new database name agriinsight.db
DB = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'agriinsight.db')

def normalize_columns(df):
    df.columns = [c.lower().strip().replace(' ', '_') for c in df.columns]
    return df

def load_rainfall(csv_path='data/rainfall.csv'):
    df = pd.read_csv(csv_path)
    df = normalize_columns(df)
    conn = sqlite3.connect(DB)
    df.to_sql('rainfall', conn, if_exists='replace', index=False)
    conn.close()
    print('Loaded rainfall:', df.shape)

def load_crops(csv_path='data/crop_production.csv'):
    df = pd.read_csv(csv_path)
    df = normalize_columns(df)
    conn = sqlite3.connect(DB)
    df.to_sql('crops', conn, if_exists='replace', index=False)
    conn.close()
    print('Loaded crops:', df.shape)

if __name__ == '__main__':
    os.makedirs('data', exist_ok=True)
    load_rainfall()
    load_crops()
    print('✅ Data loaded to agriinsight.db')
