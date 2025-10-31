import pandas as pd
from src.data_loader import get_table

def avg_rainfall(states, year_start, year_end):
    df = get_table('rainfall')
    df = df[(df['year'] >= year_start) & (df['year'] <= year_end) & (df['state'].isin(states))]
    out = df.groupby('state')['rainfall_mm'].mean().reset_index().rename(columns={'rainfall_mm':'avg_rainfall_mm'})
    return out

def top_crops(state, crop_type, year_start, year_end, m=3):
    df = get_table('crops')
    df = df[(df['year'] >= year_start) & (df['year'] <= year_end) & (df['state']==state)]
    if crop_type:
        df = df[df['crop_type'].str.contains(crop_type, case=False, na=False)]
    agg = df.groupby('crop')['production_tonnes'].sum().reset_index().sort_values('production_tonnes', ascending=False).head(m)
    return agg
