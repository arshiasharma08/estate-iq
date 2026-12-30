
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import joblib

from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from matplotlib.ticker import StrMethodFormatter

df = pd.read_csv(
    "data/dfw_home_values.csv",
    dtype={"ZipCode": str},
    parse_dates=["Date"]
)

cities = ["Dallas", "Frisco", "McKinney", "Plano", "Allen"]

features = [
    "Lag1",
    "Lag3",
    "Lag6",
    "Lag12",
    "Rolling3",
    "Rolling12"
]

forecast_results = []
evaluation_results = []

Path("models").mkdir(exist_ok=True)


def create_features(values):
    data = pd.DataFrame({"HomeValue": values})

    for lag in [1, 3, 6, 12]:
        data[f"Lag{lag}"] = data["HomeValue"].shift(lag)

    data["Rolling3"] = (
        data["HomeValue"].shift(1).rolling(3).mean()
    )

    data["Rolling12"] = (
        data["HomeValue"].shift(1).rolling(12).mean()
    )

    return data.dropna()


def recursive_forecast(model, history, months):
    history = list(history)
    predictions = []

    for i in range(months):
        row = pd.DataFrame([{
            "Lag1": history[-1],
            "Lag3": history[-3],
            "Lag6": history[-6],
            "Lag12": history[-12],
            "Rolling3": np.mean(history[-3:]),
            "Rolling12": np.mean(history[-12:])
        }])

        prediction = model.predict(row[features])[0]

        predictions.append(prediction)
        history.append(prediction)

    return np.array(predictions)


plt.figure(figsize=(12, 6))

for city in cities:
    monthly = (
        df[df["City"] == city]
        .groupby("Date")["HomeValue"]
        .mean()
        .sort_index()
        .asfreq("ME")
    )

    if monthly.isna().any() or len(monthly) < 36:
        print(f"Skipping {city}: incomplete history")
        continue

    train = monthly.iloc[:-12]
    test = monthly.iloc[-12:]

    training_data = create_features(train)

    model = LinearRegression()

    model.fit(
        training_data[features],
        training_data["HomeValue"]
    )

    test_predictions = recursive_forecast(
        model, train, 12
    )

    mae = mean_absolute_error(test, test_predictions)

    rmse = np.sqrt(
        mean_squared_error(test, test_predictions)
    )

    baseline = np.full(12, train.iloc[-1])

    baseline_mae = mean_absolute_error(test, baseline)

    evaluation_results.append({
        "City": city,
        "MAE": mae,
        "RMSE": rmse,
        "Baseline MAE": baseline_mae
    })

    full_data = create_features(monthly)

    model.fit(
        full_data[features],
        full_data["HomeValue"]
    )

    future_predictions = recursive_forecast(
        model, monthly, 12
    )

    future_dates = pd.date_range(
        start=monthly.index[-1] + pd.offsets.MonthEnd(1),
        periods=12,
        freq="ME"
    )

    for i in range(12):
        forecast_results.append({
            "City": city,
            "Date": future_dates[i],
            "PredictedValue": future_predictions[i]
        })

    joblib.dump(
        model,
        f"models/{city.lower()}_model.joblib"
    )

    line, = plt.plot(
        monthly.index[-36:],
        monthly.iloc[-36:],
        label=city
    )

    plt.plot(
        [monthly.index[-1]] + list(future_dates),
        [monthly.iloc[-1]] + list(future_predictions),
        linestyle="--",
        color=line.get_color()
    )

forecasts = pd.DataFrame(forecast_results)
evaluation = pd.DataFrame(evaluation_results)

forecasts.to_csv("data/future_forecasts.csv", index=False)

evaluation.to_csv(
    "data/forecast_evaluation.csv",
    index=False
)

print("\n12-Month Forecast Evaluation:")
print(evaluation.round(2).to_string(index=False))

print("\nFuture Home Value Predictions:")
print(forecasts.round(2).to_string(index=False))

print("\nForecasts and models saved successfully!")

plt.title("DFW 12-Month Home Value Forecast")
plt.xlabel("Year")
plt.ylabel("Home Value ($)")
plt.gca().yaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
