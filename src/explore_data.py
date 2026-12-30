import pandas as pd

df = pd.read_csv("data/zillow_home_values.csv")

print("Dataset dimensions:")
print(df.shape)

print("\nFirst 5 rows:")
print(df.head())

print("\nFirst 15 column names:")
print(df.columns[:15].tolist())

print("\nData types:")
print(df.dtypes.head(15))

print("\nTotal missing values:")
