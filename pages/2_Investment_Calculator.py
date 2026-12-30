import streamlit as st
import pandas as pd
import plotly.express as px

from src.investment_calculator import (
    mortgage_payment,
    calculate_effective_rent,
    calculate_noi,
    calculate_cap_rate,
    calculate_cash_flow,
    calculate_cash_on_cash,
    calculate_investment_profit,
    calculate_future_value,
    remaining_mortgage_balance,
)

st.set_page_config(
    page_title="EstateIQ | Investment Calculator",
    page_icon=":material/analytics:",
    layout="wide"
)

st.title("Real Estate Investment Calculator")

st.write(
    "Evaluate rental property profitability, financing costs, "
    "cash flow, and long-term investment returns."
)

st.divider()

st.subheader("Property and Financing Information")

col1, col2, col3 = st.columns(3)

with col1:
    price = st.number_input(
        "Property Price ($)",
        min_value=1000,
        value=500000,
        step=10000
    )

    down_payment_percent = st.slider(
        "Down Payment (%)",
        5, 100, 20
    )

with col2:
    interest_rate = st.number_input(
        "Annual Interest Rate (%)",
        min_value=0.0,
        max_value=20.0,
        value=6.5,
        step=0.25
    )

    years = st.selectbox(
        "Mortgage Term (Years)",
        [10, 15, 20, 25, 30],
        index=4
    )

with col3:
    closing_costs = st.number_input(
        "Closing Costs ($)",
        min_value=0,
        value=10000,
        step=1000
    )

    down_payment = price * down_payment_percent / 100

    st.metric(
        "Down Payment",
        f"${down_payment:,.2f}"
    )

st.divider()

st.subheader("Rental Income and Operating Expenses")

col1, col2, col3 = st.columns(3)

with col1:
    monthly_rent = st.number_input(
        "Monthly Rental Income ($)",
        min_value=0,
        value=4000,
        step=100
    )

with col2:
    monthly_expenses = st.number_input(
        "Monthly Operating Expenses ($)",
        min_value=0,
        value=1000,
        step=100
    )

with col3:
    vacancy_rate = st.slider(
        "Vacancy Rate (%)",
        0, 100, 5
    )

st.divider()

st.subheader("Long-Term Investment Assumptions")

col1, col2, col3 = st.columns(3)

with col1:
    appreciation_rate = st.number_input(
        "Annual Appreciation (%)",
        min_value=-10.0,
        max_value=20.0,
        value=3.0,
        step=0.5
    )

with col2:
    holding_period = st.slider(
        "Holding Period (Years)",
        1, years, min(10, years)
    )

with col3:
    selling_cost_rate = st.number_input(
        "Selling Costs (%)",
        min_value=0.0,
        max_value=20.0,
        value=6.0,
        step=0.5
    )

mortgage = mortgage_payment(
    price, down_payment, interest_rate, years
)

effective_rent = calculate_effective_rent(
    monthly_rent, vacancy_rate
)

noi = calculate_noi(
    effective_rent, monthly_expenses
)

cap_rate = calculate_cap_rate(noi, price)

annual_cash_flow = calculate_cash_flow(
    noi, mortgage
)

monthly_cash_flow = annual_cash_flow / 12

cash_invested = down_payment + closing_costs

cash_on_cash = calculate_cash_on_cash(
    annual_cash_flow, cash_invested
)

st.divider()

st.subheader("Investment Performance")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Monthly Mortgage",
    f"${mortgage:,.2f}"
)

col2.metric(
    "Annual Net Operating Income",
    f"${noi:,.2f}"
)

col3.metric(
    "Capitalization Rate",
    f"{cap_rate:.2f}%"
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Monthly Cash Flow",
    f"${monthly_cash_flow:,.2f}"
)

col5.metric(
    "Annual Cash Flow",
    f"${annual_cash_flow:,.2f}"
)

col6.metric(
    "Cash-on-Cash Return",
    f"{cash_on_cash:.2f}%"
)

if monthly_cash_flow > 0:
    st.success("This property generates positive monthly cash flow.")
elif monthly_cash_flow < 0:
    st.warning("This property generates negative monthly cash flow.")
else:
    st.info("This property breaks even on monthly cash flow.")

st.divider()

st.subheader("Long-Term Investment Analysis")

results = calculate_investment_profit(
    price=price,
    down_payment=down_payment,
    interest_rate=interest_rate,
    years=years,
    monthly_rent=monthly_rent,
    monthly_expenses=monthly_expenses,
    vacancy_rate=vacancy_rate,
    closing_costs=closing_costs,
    appreciation_rate=appreciation_rate,
    holding_period=holding_period,
    selling_cost_rate=selling_cost_rate
)

col1, col2 = st.columns(2)

for i, (key, value) in enumerate(results.items()):
    column = col1 if i % 2 == 0 else col2

    if key == "ROI (%)":
        column.metric(key, f"{value:.2f}%")
    else:
        column.metric(key, f"${value:,.2f}")

st.divider()

st.subheader("Property Value and Equity Projection")

projection = []

for year in range(holding_period + 1):

    future_value = calculate_future_value(
        price, appreciation_rate, year
    )

    if year == 0:
        balance = price - down_payment
    else:
        balance = remaining_mortgage_balance(
            price,
            down_payment,
            interest_rate,
            years,
            year
        )

    equity = future_value - balance

    projection.append({
        "Year": year,
        "Property Value": future_value,
        "Remaining Mortgage": balance,
        "Property Equity": equity
    })

projection_df = pd.DataFrame(projection)

fig = px.line(
    projection_df,
    x="Year",
    y=[
        "Property Value",
        "Remaining Mortgage",
        "Property Equity"
    ],
    markers=True,
    color_discrete_sequence=[
        "#168C88",
        "#D97706",
        "#2563EB"
    ],
    labels={
        "value": "Amount ($)",
        "variable": "Financial Metric"
    }
)

fig.update_layout(
    template="plotly_white",
    height=450,
    yaxis_tickprefix="$",
    yaxis_tickformat=",",
    legend_title_text=""
)

st.plotly_chart(fig, width="stretch")

st.divider()

st.caption(
    "EstateIQ | Real Estate Investment Analytics | "
    "Projections are estimates for educational and research purposes. "
    "Actual investment returns may vary."
)
