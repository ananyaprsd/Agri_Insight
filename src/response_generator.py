def format_rainfall_answer(df):
    lines = []
    for _, row in df.iterrows():
        lines.append(f"{row['state']}: {row['avg_rainfall_mm']:.1f} mm/year")
    return '\n'.join(lines)

def format_top_crops(df):
    lines = []
    for _, row in df.iterrows():
        lines.append(f"{row['crop']}: {int(row['production_tonnes'])} tonnes")
    return '\n'.join(lines)
