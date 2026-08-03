import pandas as pd

df = pd.read_csv("Agra_magicbricks.csv")

df = df.drop_duplicates()

df["floors"] = df["floors"].fillna(df["floors"].median())
df["bathrooms"] = df["bathrooms"].fillna(df["bathrooms"].median())
df["carpet_area"] = df["carpet_area"].fillna(df["carpet_area"].median())
df["price_per_sq_ft"] = df["price_per_sq_ft"].fillna(df["price_per_sq_ft"].median())

print(df.info())
print(df.isnull().sum())

df.to_csv("Agra_magicbricks_cleaned.csv", index=False)