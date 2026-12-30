from matplotlib.ticker import StrMethodFormatter
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "data/dfw_home_values.csv",
    dtype={"ZipCode": str},
    parse_dates=["Date"]
)

latest_date = df["Date"].max()

latest = df[df["Date"] == latest_date]

city_values = latest.groupby("City")["HomeValue"].mean()

city_values = city_values.sort_values(ascending=False)

print("Latest available date:")
print(latest_date)

print("\nTop 10 most expensive cities:")
print(city_values.head(10).round(2))

print("\nTop 10 least expensive cities:")
print(city_values.tail(10).sort_values().round(2))

print("\nAverage DFW ZIP code home value:")
print(round(latest["HomeValue"].mean(), 2))

city_values.head(10).sort_values().plot(
    kind="barh",
    color="steelblue",
    figsize=(10, 6)
)

plt.title("Top 10 DFW Cities by Typical Home Value")
plt.xlabel("Home Value ($)")
plt.ylabel("City")
plt.gca().xaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)
plt.tight_layout()
plt.show()
