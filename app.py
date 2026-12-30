import streamlit as st

st.set_page_config(
    page_title="EstateIQ",
    page_icon=":material/analytics:",
    layout="wide",
    initial_sidebar_state="expanded"
)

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

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: white;
    }
</style>
""", unsafe_allow_html=True)

overview = st.Page(
    "pages/0_Market_Overview.py",
    title="Market Overview",
    icon=":material/dashboard:",
    default=True
)

forecast = st.Page(
    "pages/1_Market_Forecast.py",
    title="Market Forecast",
    icon=":material/trending_up:"
)

investment = st.Page(
    "pages/2_Investment_Calculator.py",
    title="Investment Calculator",
    icon=":material/calculate:"
)

with st.sidebar:
    st.title("EstateIQ")
    st.caption("Real Estate Intelligence")
    st.divider()

navigation = st.navigation([
    overview,
    forecast,
    investment
])

navigation.run()
