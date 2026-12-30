import pandas as pd

# 1. Raw sales data load karein
df = pd.read_csv("sales_data.csv",on_bad_lines="skip")

# 2. Duplicate rows hatayein
df = df.drop_duplicates()

# 3. Missing values (khali jagah) ko bharein
for col in df.columns:
    if df[col].dtype in ["int64", "float64"]:
        df[col] = df[col].fillna(0)
    else:
        df[col] = df[col].fillna("Unknown")

# 4. Cleaned data ko nayi file mein save karein
df.to_csv("cleaned_sales_data.csv", index=False)

print("Data cleaning complete! Saved as cleaned_sales_data.csv")

