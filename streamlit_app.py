
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="70MJP CreditScore",
    page_icon="📊",
    layout="wide"
)

# Application header
st.title("70MJP CreditScore")
st.caption("Financial Intelligence & Credit Simulator")

st.divider()

# Sidebar - Interactive inputs
with st.sidebar:

    st.header("Your Financial Profile")

    st.subheader("Income")

    salary = st.number_input(
        "Monthly take-home salary (£)",
        min_value=0,
        value=2800,
        step=100
    )

    st.subheader("Living Expenses")

    rent = st.number_input("Rent / Mortgage (£)", 0, 20000, 850)
    electricity = st.number_input("Electricity & Gas (£)", 0, 5000, 150)
    groceries = st.number_input("Groceries (£)", 0, 5000, 300)
    transport = st.number_input("Transport (£)", 0, 5000, 150)
    other = st.number_input("Other Expenses (£)", 0, 5000, 200)

    st.subheader("Credit Profile")

    balance = st.number_input("Credit Card Balance (£)", 0, 100000, 3000)
    limit = st.number_input("Credit Limit (£)", 1, 100000, 5000)
    missed = st.slider("Missed Payments", 0, 10, 1)
    history = st.slider("Credit History (Years)", 0, 30, 4)

# Navigation tabs
overview, simulator, insights = st.tabs([
    "Financial Overview",
    "Credit Simulator",
    "Financial Insights"
])

with overview:

    st.subheader("Your Financial Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Monthly Income", f"£{salary:,}")
    col2.metric("Monthly Expenses", "—")
    col3.metric("Disposable Income", "—")
    col4.metric("Annual Savings", "—")

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Expense Breakdown")
        st.info("Expense chart coming soon")

    with right:
        st.subheader("Financial Health")
        st.info("Financial indicators coming soon")

with simulator:

    st.subheader("What-If Credit Score Simulator")
    st.info("SQL scoring engine coming soon")

with insights:

    st.subheader("Your Financial Insights")
    st.info("SQL-driven insights coming soon")
