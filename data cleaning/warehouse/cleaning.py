from pathlib import Path
import pandas as pd

file_path = Path(__file__).parent / "warehouse_messy_data.csv"
print(file_path)

df = pd.read_csv(file_path)

df = df.drop_duplicates()

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

df["product_name"] = df["product_name"].str.strip().str.title()
df["category"] = df["category"].str.strip().str.title()
df["warehouse"] = df["warehouse"].str.strip().str.title()
df["location"] = df["location"].str.strip().str.title()
df["supplier"] = df["supplier"].str.strip().str.title()
df["status"] = df["status"].str.strip().str.title()

df["quantity"] = df["quantity"].replace({
    "two hundred": 200
})

df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
df["quantity"] = df["quantity"].fillna(df["quantity"].median()).astype(int)

df["price"] = pd.to_numeric(df["price"], errors="coerce")
df["price"] = df["price"].fillna(df["price"].median())

df["last_restocked"] = pd.to_datetime(
    df["last_restocked"],
    format="%d/%m/%Y",
    errors="coerce"
)

df["last_restocked"] = df["last_restocked"].fillna(
    df["last_restocked"].mode()[0]
)

print(df.info())
print(df.isnull().sum())

df.to_csv(r"C:\Users\kisha\OneDrive\Desktop\Programming\Python\Python Library\Pandas\data cleaning\warehouse\warehousewarehouse_cleaned_data.csv",index=False)