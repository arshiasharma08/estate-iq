import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

df = pd.read_csv(
    "data/dfw_home_values.csv",
    parse_dates=["Date"]
)

city = df[df["City"] == "Frisco"]

monthly = city.groupby("Date")["HomeValue"].mean()
monthly = monthly.reset_index().sort_values("Date")


monthly["Month"] = (
    (monthly["Date"].dt.year - monthly["Date"].dt.year.min()) * 12
    + monthly["Date"].dt.month
)

X = monthly[["Month"]]
y = monthly["HomeValue"]

split = int(len(monthly) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]

y_train = y.iloc[:split]
y_test = y.iloc[split:]

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

baseline = np.full(len(y_test), y_test.iloc[-1])
baseline_mae = mean_absolute_error(y_test, baseline)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print(f"MAE: ${mae:,.2f}")
print(f"RMSE: ${rmse:,.2f}")
print(f"R2 Score: {r2:.4f}")
print(f"Baseline MAE: ${baseline_mae:,.2f}")

plt.figure(figsize=(12, 6))

plt.plot(monthly["Date"], y, label="Actual Home Values")

plt.plot(
    monthly["Date"].iloc[split:],
    predictions,
    label="Predicted Home Values",
    linestyle="--"
)

plt.title("Frisco Home Value Prediction")
plt.xlabel("Year")
plt.ylabel("Home Value ($)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
