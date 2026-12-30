import pandas as pd

df = pd.read_csv("data/zillow_home_values.csv")

dfw = df[
    (df["State"] == "TX") &
    (df["Metro"].str.contains("Dallas-Fort Worth", na=False))
].copy()

dfw = dfw.rename(columns={
    "RegionName": "ZipCode",
    "CountyName": "County"
})

dfw["ZipCode"] = dfw["ZipCode"].astype(str).str.zfill(5)

date_columns = dfw.columns[9:]

dfw_long = dfw.melt(
    id_vars=["ZipCode", "City", "County", "State", "Metro"],
    value_vars=date_columns,
    var_name="Date",
    value_name="HomeValue"
)

dfw_long["Date"] = pd.to_datetime(dfw_long["Date"])

print("Missing home values:")
print(dfw_long["HomeValue"].isna().sum())

dfw_long = dfw_long.dropna(subset=["HomeValue"])

dfw_long = dfw_long.drop_duplicates()

dfw_long = dfw_long.sort_values(["ZipCode", "Date"])

dfw_long = dfw_long.reset_index(drop=True)

print("\nCleaned dataset dimensions:")
print(dfw_long.shape)

print("\nFirst 10 rows:")
print(dfw_long.head(10))

dfw_long.to_csv("data/dfw_home_values.csv", index=False)

print("\nCleaned dataset saved successfully!")
