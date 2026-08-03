import pandas as pd

data = pd.read_csv('warehousewarehouse_cleaned_data.csv')
print(data.describe())
print(data.info())