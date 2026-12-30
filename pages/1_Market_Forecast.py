import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from pathlib import Path

st.set_page_config(
    page_title="Market Forecast | EstateIQ",
    page_icon=":material/analytics:",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parents[1]

DEMO_MODE = not (BASE_DIR / "data").exists()

DATA_DIR = BASE_DIR / ("demo_data" if DEMO_MODE else "data")

st.title("Housing Market Forecast")

if DEMO_MODE:
    st.info(
        "Demo Mode: Forecasts and model performance "
        "are based on synthetic housing data."
    )

st.markdown(
    "Explore predicted home values across the DFW housing "
    "market using 12-month forecasting models."
)


@st.cache_data
def load_data():
    historical = pd.read_csv(DATA_DIR / "dfw_home_values.csv")
    forecasts = pd.read_csv(DATA_DIR / "future_forecasts.csv")
    evaluation = pd.read_csv(DATA_DIR / "forecast_evaluation.csv")

    historical["Date"] = pd.to_datetime(historical["Date"])
    forecasts["Date"] = pd.to_datetime(forecasts["Date"])

    return historical, forecasts, evaluation


historical, forecasts, evaluation = load_data()

cities = sorted(forecasts["City"].unique())

selected_city = st.selectbox(
    "Select a housing market",
    cities,
    index=cities.index("Dallas") if "Dallas" in cities else 0
)

city_history = historical[
    historical["City"] == selected_city
].groupby("Date", as_index=False)["HomeValue"].mean()

city_history = city_history.sort_values("Date")

city_forecast = forecasts[
    forecasts["City"] == selected_city
].sort_values("Date")

current_value = city_history["HomeValue"].iloc[-1]
predicted_value = city_forecast["PredictedValue"].iloc[-1]

predicted_change = (
    (predicted_value - current_value) / current_value
) * 100

st.divider()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Current Home Value",
    f"${current_value:,.0f}"
)

col2.metric(
    "Predicted Home Value",
    f"${predicted_value:,.0f}"
)

col3.metric(
    "Projected Change",
    f"{predicted_change:.2f}%"
)

col4.metric(
    "Forecast Horizon",
    "12 Months"
)

st.divider()

st.subheader(f"{selected_city} Home Value Forecast")

recent_history = city_history.tail(36)

fig = go.Figure()

fig.add_trace(
    go.Scatter(
        x=recent_history["Date"],
        y=recent_history["HomeValue"],
        mode="lines",
        name="Historical Values",
        line=dict(color="#168C88", width=3)
    )
)

forecast_dates = [city_history["Date"].iloc[-1]]
forecast_dates += city_forecast["Date"].tolist()

forecast_values = [current_value]
forecast_values += city_forecast["PredictedValue"].tolist()

fig.add_trace(
    go.Scatter(
        x=forecast_dates,
        y=forecast_values,
        mode="lines+markers",
        name="Predicted Values",
        line=dict(
            color="#E59A35",
            width=3,
            dash="dash"
        )
    )
)

fig.update_layout(
    template="plotly_white",
    height=500,
    xaxis_title="Date",
    yaxis_title="Home Value ($)",
    yaxis_tickprefix="$",
    yaxis_tickformat=",",
    hovermode="x unified",
    legend=dict(
        orientation="h",
        y=1.1
    )
)

st.plotly_chart(fig, width="stretch")

st.divider()

st.subheader("Model Performance")

city_evaluation = evaluation[
    evaluation["City"] == selected_city
]

if not city_evaluation.empty:
    mae = city_evaluation["MAE"].iloc[0]
    rmse = city_evaluation["RMSE"].iloc[0]
    baseline = city_evaluation["Baseline MAE"].iloc[0]

    col1, col2, col3 = st.columns(3)

    col1.metric("Mean Absolute Error", f"${mae:,.2f}")
    col2.metric("RMSE", f"${rmse:,.2f}")
    col3.metric("Baseline MAE", f"${baseline:,.2f}")

    if mae < baseline:
        improvement = (baseline - mae) / baseline * 100

        st.success(
            f"The forecasting model reduced MAE by "
            f"{improvement:.2f}% compared with the baseline."
        )
    else:
        st.warning(
            "The forecasting model did not outperform "
            "the baseline for this market."
        )

st.divider()

st.subheader("Monthly Forecast Data")

display_forecast = city_forecast.copy()

display_forecast["Date"] = (
    display_forecast["Date"].dt.strftime("%B %Y")
)

st.dataframe(
    display_forecast,
    column_config={
        "PredictedValue": st.column_config.NumberColumn(
            "Predicted Home Value",
            format="dollar"
        )
    },
    hide_index=True,
    width="stretch"
)

st.download_button(
    label="Download Forecast CSV",
    data=city_forecast.to_csv(index=False),
    file_name=f"{selected_city.lower()}_forecast.csv",
    mime="text/csv"
)

st.divider()

st.caption(
    "EstateIQ | Data Source: Zillow | Forecasts are estimates "
    "for educational and research purposes, not guarantees "
    "of future market performance."
)
