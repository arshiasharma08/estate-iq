
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

df = pd.read_csv(
    "data/dfw_home_values.csv",
    dtype={"ZipCode": str},
    parse_dates=["Date"]
)

city = df[df["City"] == "Frisco"]

monthly = city.groupby("Date")["HomeValue"].mean()
monthly = monthly.reset_index().sort_values("Date")

monthly["Month"] = (
    monthly["Date"].dt.year * 12
    + monthly["Date"].dt.month
)

monthly["Month"] -= monthly["Month"].iloc[0]

monthly["Lag1"] = monthly["HomeValue"].shift(1)
monthly["Lag3"] = monthly["HomeValue"].shift(3)
monthly["Lag12"] = monthly["HomeValue"].shift(12)

monthly["Rolling3"] = (
    monthly["HomeValue"].shift(1).rolling(3).mean()
)

monthly["Rolling12"] = (
    monthly["HomeValue"].shift(1).rolling(12).mean()
)

monthly = monthly.dropna().reset_index(drop=True)

features = [
    "Month",
    "Lag1",
    "Lag3",
    "Lag12",
    "Rolling3",
    "Rolling12"
]

X = monthly[features]
y = monthly["HomeValue"]

split = int(len(monthly) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]

y_train = y.iloc[:split]
y_test = y.iloc[split:]

models = {
    "Linear Regression": LinearRegression(),
    "Polynomial Regression": make_pipeline(
        PolynomialFeatures(degree=2),
        LinearRegression()
    ),
    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        random_state=42
    ),
    "Gradient Boosting": GradientBoostingRegressor(
        n_estimators=100,
        random_state=42
    )
}

results = []

baseline = X_test["Lag1"]

results.append({
    "Model": "Baseline",
    "MAE": mean_absolute_error(y_test, baseline),
    "RMSE": np.sqrt(
        mean_squared_error(y_test, baseline)
    ),
    "R2": r2_score(y_test, baseline)
})

plt.figure(figsize=(12, 6))

plt.plot(
    monthly["Date"],
    y,
    label="Actual Home Values",
    color="black",
    linewidth=2
)

for name, model in models.items():
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(
        mean_squared_error(y_test, predictions)
    )
    r2 = r2_score(y_test, predictions)

    results.append({
        "Model": name,
        "MAE": mae,
        "RMSE": rmse,
        "R2": r2
    })

    plt.plot(
        monthly["Date"].iloc[split:],
        predictions,
        label=name,
        linestyle="--"
    )

comparison = pd.DataFrame(results)
comparison = comparison.sort_values("MAE")

print("Model Performance Comparison:")
print(comparison.round(2).to_string(index=False))

comparison.to_csv(
    "data/model_comparison.csv",
    index=False
)

plt.title("Frisco Home Value Model Comparison")
plt.xlabel("Year")
plt.ylabel("Home Value ($)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
