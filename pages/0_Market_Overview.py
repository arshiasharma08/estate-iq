import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="EstateIQ",
    page_icon=":material/analytics:",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "dfw_home_values.csv",
    "market_growth.csv",
    "future_forecasts.csv",
    "forecast_evaluation.csv"
]

DATA_DIR = BASE_DIR / "data"

DEMO_MODE = not all(
    (DATA_DIR / file).exists()
    for file in REQUIRED_FILES
)

if DEMO_MODE:
    DATA_DIR = BASE_DIR / "demo_data"

st.markdown("""
<style>
    .stApp {
        background-color: #F4F7FB;
        color: #10243A;
    }

    [data-testid="stSidebar"] {
        background-color: #10243A;
    }

    [data-testid="stSidebar"] * {
        color: white;
    }

    [data-testid="stMetric"] {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #E2E8F0;
    }

    [data-testid="stMetric"] * {
        color: #10243A;
    }

    h1, h2, h3 {
        color: #10243A;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    home_values = pd.read_csv(
        DATA_DIR / "dfw_home_values.csv",
        dtype={"ZipCode": str}
    )

    growth = pd.read_csv(
        DATA_DIR / "market_growth.csv"
    )

    home_values["Date"] = pd.to_datetime(
        home_values["Date"]
    )

    return home_values, growth


home_values, growth = load_data()

st.title("EstateIQ")

if DEMO_MODE:
    st.info(
        "Demo Mode: Housing values and forecasts "
        "are based on synthetic data for demonstration purposes."
    )

st.subheader("Real Estate Intelligence & Investment Analytics")

st.write(
    "Explore historical housing trends, analyze market "
    "performance, forecast future home values, and "
    "evaluate real estate investment opportunities."
)

st.divider()

latest = home_values[
    home_values["Date"] == home_values["Date"].max()
]

city_values = latest.groupby(
    "City", as_index=False
)["HomeValue"].mean()

average_value = city_values["HomeValue"].mean()

st.header("Market Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Historical Records",
    f"{len(home_values):,}"
)

col2.metric(
    "Markets Analyzed",
    home_values["City"].nunique()
)

col3.metric(
    "Average Home Value",
    f"${average_value:,.0f}"
)

col4.metric(
    "Forecast Horizon",
    "12 Months"
)

st.divider()

st.subheader("Current 15 Housing Markets by Home Value")

city_values = city_values.sort_values(
    "HomeValue", ascending=False
)

fig = px.bar(
    city_values.head(15),
    x="City",
    y="HomeValue",
    text_auto="$,.0f",
    color_discrete_sequence=["#168C88"],
    labels={
        "HomeValue": "Average Home Value ($)"
    }
)

fig.update_layout(
    template="plotly_white",
    height=450,
    xaxis_title="City",
    yaxis_tickprefix="$",
    yaxis_tickformat=","
)

st.plotly_chart(fig, width="stretch")

st.divider()

st.subheader("Historical Housing Market Trends")

monthly = home_values.groupby(
    ["City", "Date"],
    as_index=False
)["HomeValue"].mean()

selected_cities = st.multiselect(
    "Select cities to compare",
    options=sorted(monthly["City"].unique()),
    default=["Dallas", "Frisco", "McKinney", "Plano", "Allen"]
)

filtered = monthly[
    monthly["City"].isin(selected_cities)
]

trend_fig = px.line(
    filtered,
    x="Date",
    y="HomeValue",
    color="City",
    labels={
        "HomeValue": "Average Home Value ($)",
        "Date": "Year"
    }
)

trend_fig.update_layout(
    template="plotly_white",
    height=500,
    yaxis_tickprefix="$",
    yaxis_tickformat=","
)

st.plotly_chart(
    trend_fig,
    width="stretch"
)

st.divider()

st.subheader("Market Growth Statistics")

st.dataframe(
    growth,
    width="stretch",
    hide_index=True
)

st.divider()

st.caption(
    "EstateIQ | DFW Real Estate Analytics | "
    "Data Source: Zillow | Educational and Research Purposes"
)
