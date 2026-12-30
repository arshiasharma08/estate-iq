import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter

df = pd.read_csv(
    "data/dfw_home_values.csv",
    dtype={"ZipCode": str},
    parse_dates=["Date"]
)

cities = ["Frisco", "Plano", "Allen", "Dallas", "McKinney"]

selected = df[df["City"].str.lower().isin(
    [city.lower() for city in cities]
)]

trends = selected.groupby(
    ["Date", "City"]
)["HomeValue"].mean().unstack()

trends.plot(figsize=(12, 6), linewidth=2)

plt.title("Historical Home Value Trends in DFW")
plt.xlabel("Year")
plt.ylabel("Home Value ($)")

plt.gca().yaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

plt.legend(title="City")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
