import pandas as pd

df = pd.read_csv(
    "data/dfw_home_values.csv",
    dtype={"ZipCode": str},
    parse_dates=["Date"]
)

cities = ["Frisco", "Plano", "Allen", "Dallas", "McKinney"]

selected = df[df["City"].isin(cities)]

trends = selected.groupby(
    ["Date", "City"]
)["HomeValue"].mean().unstack()

results = []

for city in cities:
    values = trends[city].dropna().sort_index()

    initial = values.iloc[0]
    current = values.iloc[-1]
    peak = values.max()

    years = (values.index[-1] - values.index[0]).days / 365.25

    appreciation = ((current / initial) - 1) * 100

    cagr = ((current / initial) ** (1 / years) - 1) * 100

    previous_date = values.index[-1] - pd.offsets.MonthEnd(12)
    previous_value = values.get(previous_date, float("nan"))

    yoy = ((current / previous_value) - 1) * 100

    peak_decline = ((current / peak) - 1) * 100

    results.append({
        "City": city,
        "Initial Value": initial,
        "Current Value": current,
        "Appreciation (%)": appreciation,
        "CAGR (%)": cagr,
        "YoY Growth (%)": yoy,
        "Peak Decline (%)": peak_decline
    })

growth = pd.DataFrame(results)

growth = growth.sort_values(
    "CAGR (%)", ascending=False
)

print(growth.round(2).to_string(index=False))

growth.to_csv("data/market_growth.csv", index=False)

print("Market growth analysis saved successfully!")
