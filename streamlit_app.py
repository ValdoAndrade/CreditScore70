
import streamlit as st
import plotly.graph_objects as go
import sqlite3
from pathlib import Path


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="70MJP CreditScore",
    page_icon="📊",
    layout="wide"
)

st.title("70MJP CreditScore")

st.caption(
    "Explore. Simulate. Understand your credit profile."
)

st.divider()


# ==========================================
# 2. SIDEBAR INPUTS
# ==========================================

with st.sidebar:

    st.header("Your Credit Profile")

    # Financial Information

    with st.expander(
        "Financial Information",
        expanded=True
    ):

        salary = st.number_input(
            "Monthly Take-Home Salary (£)",
            min_value=0,
            value=2800,
            step=100
        )

        rent = st.number_input(
            "Monthly Rent / Mortgage (£)",
            min_value=0,
            value=850,
            step=50
        )

        bills = st.number_input(
            "Monthly Bills (£)",
            min_value=0,
            value=350,
            step=50
        )

        employment = st.selectbox(
            "Employment Status",
            [
                "Full-time",
                "Part-time",
                "Self-employed",
                "Unemployed",
                "Student",
                "Retired"
            ]
        )

    # Credit Information

    with st.expander(
        "Credit Information",
        expanded=True
    ):

        has_credit = st.radio(
            "Do you currently have credit or loans?",
            ["Yes", "No"],
            horizontal=True
        )

        if has_credit == "Yes":

            monthly_debt = st.number_input(
                "Monthly Debt Repayments (£)",
                min_value=0,
                value=250,
                step=50
            )

            card_balance = st.number_input(
                "Total Revolving Credit Balance (£)",
                min_value=0,
                value=3000,
                step=100
            )

            credit_limit = st.number_input(
                "Total Revolving Credit Limit (£)",
                min_value=0,
                value=5000,
                step=100
            )

        else:

            monthly_debt = 0
            card_balance = 0
            credit_limit = 0

        credit_history = st.slider(
            "Credit History (Years)",
            min_value=0,
            max_value=50,
            value=4
        )

        credit_applications = st.number_input(
            "Credit Applications (Last 12 Months)",
            min_value=0,
            value=2,
            step=1
        )

        bank_accounts = st.number_input(
            "Number of Bank Accounts",
            min_value=0,
            value=2,
            step=1
        )

    # Payment History

    with st.expander("Payment History"):

        total_payments = st.number_input(
            "Scheduled Repayments (Last 12 Months)",
            min_value=0,
            value=24,
            step=1
        )

        missed_payments = st.number_input(
            "Missed or Late Repayments",
            min_value=0,
            max_value=total_payments,
            value=min(1, total_payments),
            step=1,
            disabled=total_payments == 0
        )

        adverse_records = st.number_input(
            "Defaults / CCJs (Last 6 Years)",
            min_value=0,
            value=0,
            step=1
        )

    # Personal Stability

    with st.expander("Personal Stability"):

        address_years = st.slider(
            "Years at Current Address",
            min_value=0,
            max_value=50,
            value=3
        )

        electoral = st.radio(
            "Registered on the Electoral Roll?",
            ["Yes", "No", "Not sure"]
        )

    st.divider()

    st.button(
        "Refresh SQL Results",
        width="stretch"
    )


# ==========================================
# 3. SQL INPUT PARAMETERS
# ==========================================

parameters = {

    "salary": salary,
    "rent": rent,
    "bills": bills,
    "employment": employment,

    "has_credit": has_credit,
    "monthly_debt": monthly_debt,
    "card_balance": card_balance,
    "credit_limit": credit_limit,

    "credit_history": credit_history,
    "credit_applications": credit_applications,
    "bank_accounts": bank_accounts,

    "total_payments": total_payments,
    "missed_payments": missed_payments,
    "adverse_records": adverse_records,

    "address_years": address_years,
    "electoral": electoral

}


# ==========================================
# 4. DATABASE CONNECTION
# ==========================================

sql_path = (
    Path(__file__).parent
    / "sql"
    / "credit_scoring.sql"
)

try:

    query = sql_path.read_text(
        encoding="utf-8"
    )

    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row

    try:

        rows = conn.execute(
            query,
            parameters
        ).fetchmany(2)

    finally:

        conn.close()

    if len(rows) != 1:

        st.warning(
            "SQL must return exactly one row."
        )

        st.stop()

    result = dict(rows[0])

except (sqlite3.Error, OSError) as error:

    st.error("Unable to execute SQL query.")

    st.code(str(error))

    st.info(
        "Check credit_scoring.sql, save it "
        "and refresh the application."
    )

    st.stop()


# ==========================================
# 5. VALIDATE SQL OUTPUT
# ==========================================

required_columns = [

    "baseline_score",
    "credit_score",
    "score_change",
    "credit_rating",

    "payment_points",
    "adverse_points",
    "utilisation_points",
    "history_points",
    "application_points",
    "electoral_points",
    "address_points",

    "credit_utilisation",
    "on_time_payment_ratio",
    "debt_to_income",
    "disposable_income",

    "utilisation_insight",
    "payment_insight",
    "application_insight",
    "affordability_insight"

]

missing_columns = [
    column
    for column in required_columns
    if column not in result
]

if missing_columns:

    st.error("Missing SQL output columns.")

    st.write(missing_columns)

    st.stop()

score_columns = [

    "baseline_score",
    "credit_score",
    "score_change",
    "payment_points",
    "adverse_points",
    "utilisation_points",
    "history_points",
    "application_points",
    "electoral_points",
    "address_points"

]

invalid_columns = [
    column
    for column in score_columns
    if not isinstance(
        result[column], (int, float)
    )
]

if invalid_columns:

    st.error("Invalid numerical SQL outputs.")

    st.write(invalid_columns)

    st.stop()


# Display formatting only

def display_value(value, prefix="", suffix=""):

    if value is None:
        return "N/A"

    return f"{prefix}{value:,.1f}{suffix}"


# ==========================================
# 6. CREDIT SCORE KPI CARDS
# ==========================================

st.subheader("Credit Score Simulator")

st.caption(
    "Educational simulation using a custom scoring model."
)

c1, c2, c3 = st.columns(3)

c1.metric(
    "Baseline Credit Score",
    result["baseline_score"],
    border=True
)

c2.metric(
    "Simulated Credit Score",
    result["credit_score"],
    border=True
)

c3.metric(
    "Potential Score Change",
    f'{result["score_change"]:+} pts',
    border=True
)

st.divider()


# ==========================================
# 7. CREDIT SCORE GAUGE
# ==========================================

left, right = st.columns(2)

with left:

    st.subheader("Your Simulated Score")

    gauge = go.Figure(go.Indicator(

        mode="gauge+number",

        value=result["credit_score"],

        number=dict(
            font=dict(
                size=55,
                color="#0F172A"
            )
        ),

        title=dict(
            text=result["credit_rating"],
            font=dict(size=22)
        ),

        gauge=dict(

            axis=dict(
                range=[300, 850]
            ),

            bar=dict(
                color="#0F172A",
                thickness=0.25
            ),

            steps=[

                dict(
                    range=[300, 580],
                    color="#EF4444"
                ),

                dict(
                    range=[580, 670],
                    color="#F59E0B"
                ),

                dict(
                    range=[670, 740],
                    color="#EAB308"
                ),

                dict(
                    range=[740, 800],
                    color="#34D399"
                ),

                dict(
                    range=[800, 850],
                    color="#047857"
                )

            ]
        )
    ))

    gauge.update_layout(

        height=320,

        margin=dict(
            t=50,
            b=20,
            l=30,
            r=30
        )
    )

    st.plotly_chart(
        gauge,
        width="stretch"
    )


# ==========================================
# 8. BASELINE VS SIMULATED SCORE
# ==========================================

with right:

    st.subheader("Before vs After")

    comparison = go.Figure(go.Bar(

        x=[
            "Baseline Score",
            "Simulated Score"
        ],

        y=[
            result["baseline_score"],
            result["credit_score"]
        ],

        marker_color=[
            "#94A3B8",
            "#059669"
        ],

        text=[
            result["baseline_score"],
            result["credit_score"]
        ],

        textposition="outside",
        textfont=dict(size=22),
        width=0.45

    ))

    comparison.update_layout(

        height=320,

        yaxis=dict(
            range=[0, 900]
        ),

        showlegend=False,

        margin=dict(
            t=30,
            b=20,
            l=10,
            r=10
        )
    )

    st.plotly_chart(
        comparison,
        width="stretch"
    )

st.divider()


# ==========================================
# 9. FINANCIAL & REPAYMENT INDICATORS
# ==========================================

st.subheader("Key Financial & Credit Indicators")

m1, m2, m3, m4 = st.columns(4)

m1.metric(

    "Disposable Income",

    display_value(
        result["disposable_income"],
        prefix="£"
    ),

    border=True
)

m2.metric(

    "Debt-to-Income Ratio",

    display_value(
        result["debt_to_income"],
        suffix="%"
    ),

    border=True
)

m3.metric(

    "Credit Utilisation",

    display_value(
        result["credit_utilisation"],
        suffix="%"
    ),

    border=True
)

m4.metric(

    "On-Time Repayments",

    display_value(
        result["on_time_payment_ratio"],
        suffix="%"
    ),

    border=True
)

st.divider()


# ==========================================
# 10. CREDIT SCORE FACTOR BREAKDOWN
# ==========================================

st.subheader("Credit Score Breakdown by Factor")

factor_names = [

    "Payment & Repayment History",
    "Defaults & CCJs",
    "Credit Utilisation",
    "Credit History",
    "Credit Applications",
    "Electoral Registration",
    "Address Stability"

]

factor_points = [

    result["payment_points"],
    result["adverse_points"],
    result["utilisation_points"],
    result["history_points"],
    result["application_points"],
    result["electoral_points"],
    result["address_points"]

]

factors = go.Figure(go.Bar(

    y=factor_names,
    x=factor_points,

    orientation="h",

    marker_color="#059669",

    text=factor_points,

    texttemplate="%{text} pts",

    textposition="outside",

    cliponaxis=False

))

factors.update_layout(

    height=380,

    xaxis=dict(
        title="Credit Factor Points",
        rangemode="tozero"
    ),

    yaxis=dict(
        autorange="reversed"
    ),

    margin=dict(
        t=20,
        b=20,
        l=10,
        r=70
    )

)

st.plotly_chart(
    factors,
    width="stretch"
)

st.divider()


# ==========================================
# 11. IMPROVEMENT OPPORTUNITIES
# ==========================================

st.subheader("Credit Improvement Opportunities")

a, b = st.columns(2)

with a:

    with st.container(border=True):

        st.markdown("**💳 Credit Utilisation**")

        st.write(
            result["utilisation_insight"]
        )

    with st.container(border=True):

        st.markdown("**📋 Credit Applications**")

        st.write(
            result["application_insight"]
        )

with b:

    with st.container(border=True):

        st.markdown("**📅 Payment History**")

        st.write(
            result["payment_insight"]
        )

    with st.container(border=True):

        st.markdown("**💰 Financial Affordability**")

        st.write(
            result["affordability_insight"]
        )

st.divider()


# ==========================================
# 12. SQL OUTPUT INSPECTOR
# ==========================================

with st.expander("View SQL Results"):

    st.json(result)


# ==========================================
# 13. DISCLAIMER
# ==========================================

st.caption(

    "Educational credit score simulator. "
    "Not an official credit bureau score "
    "or lending decision. "
    "Results are illustrative until the "
    "scoring methodology is validated."

)
