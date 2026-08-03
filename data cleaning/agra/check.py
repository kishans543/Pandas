import pandas as pd

df = pd.read_csv("Agra_magicbricks_cleaned.csv")
print(df.describe())
print(df.info())