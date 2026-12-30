from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

BASE_DIR = Path(__file__).resolve().parent.parent
DEMO_DIR = BASE_DIR / "demo_data"

DEMO_DIR.mkdir(exist_ok=True)

rng = np.random.default_rng(42)

cities = {
    "Dallas": 300000,
    "Frisco": 450000,
    "Plano": 380000,
    "McKinney": 350000,
    "Allen": 370000
}

dates = pd.date_range(
    start="2010-01-31",
    end="2026-11-30",
    freq="ME"
)

records = []

for i, (city, starting_value) in enumerate(cities.items()):
    for j in range(5):
        zip_code = str(99000 + i * 5 + j)
        base = starting_value * rng.uniform(0.8, 1.2)
        growth_rate = rng.uniform(0.002, 0.004)

        for t, date in enumerate(dates):
            trend = base * (1 + growth_rate) ** t
            seasonal = 3000 * np.sin(2 * np.pi * t / 12)
            noise = rng.normal(0, 1500)

            records.append({
                "ZipCode": zip_code,
                "City": city,
                "County": "Demo County",
                "State": "TX",
                "Metro": "Dallas-Fort Worth-Arlington, TX",
                "Date": date,
                "HomeValue": round(trend + seasonal + noise, 2)
            })

historical = pd.DataFrame(records)

historical.to_csv(
    DEMO_DIR / "dfw_home_values.csv",
    index=False
)

growth_records = []
forecast_records = []
evaluation_records = []

for city in cities:
    city_data = historical[
        historical["City"] == city
    ]

    monthly = city_data.groupby(
        "Date"
    )["HomeValue"].mean().sort_index()

    initial = monthly.iloc[0]
    current = monthly.iloc[-1]

    years = (len(monthly) - 1) / 12

    appreciation = (current / initial - 1) * 100
    cagr = ((current / initial) ** (1 / years) - 1) * 100
    yoy = (current / monthly.iloc[-13] - 1) * 100

    peak_decline = (
        (monthly / monthly.cummax() - 1).min() * 100
    )

    growth_records.append({
        "City": city,
        "Initial Value": initial,
        "Current Value": current,
        "Appreciation (%)": appreciation,
        "CAGR (%)": cagr,
        "YoY Growth (%)": yoy,
        "Peak Decline (%)": peak_decline
    })

    X = np.arange(len(monthly)).reshape(-1, 1)
    y = monthly.to_numpy()

    model = LinearRegression()

    model.fit(X[:-12], y[:-12])

    predictions = model.predict(X[-12:])
    actual = y[-12:]

    mae = np.mean(np.abs(actual - predictions))
    rmse = np.sqrt(np.mean((actual - predictions) ** 2))

    baseline_mae = np.mean(
        np.abs(actual - y[-13])
    )

    evaluation_records.append({
        "City": city,
        "MAE": mae,
        "RMSE": rmse,
        "Baseline MAE": baseline_mae
    })

    model.fit(X, y)

    future_X = np.arange(
        len(monthly),
        len(monthly) + 12
    ).reshape(-1, 1)

    future_values = model.predict(future_X)

    future_dates = pd.date_range(
        start=monthly.index[-1] + pd.offsets.MonthEnd(1),
        periods=12,
        freq="ME"
    )

    for date, value in zip(future_dates, future_values):
        forecast_records.append({
            "City": city,
            "Date": date,
            "PredictedValue": value
        })

pd.DataFrame(growth_records).to_csv(
    DEMO_DIR / "market_growth.csv",
    index=False
)

pd.DataFrame(forecast_records).to_csv(
    DEMO_DIR / "future_forecasts.csv",
    index=False
)

pd.DataFrame(evaluation_records).to_csv(
    DEMO_DIR / "forecast_evaluation.csv",
    index=False
)

print("Synthetic demo data generated successfully.")
print(f"Historical records: {len(historical):,}")
print(f"Cities: {len(cities)}")
print(f"Output directory: {DEMO_DIR}")
