import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<div style="
padding:35px;
border-radius:25px;
background:linear-gradient(
135deg,
#6366f1,
#8b5cf6,
#ec4899
);
text-align:center;
margin-bottom:25px;
">

<h1 style="color:white;">
🏥 Medical Insurance AI
</h1>

<p style="
color:white;
font-size:20px;
">
AI Powered Healthcare Cost Prediction Platform
</p>

</div>
""", unsafe_allow_html=True)

conn = sqlite3.connect(
    "database/insurance.db",
    check_same_thread=False
)

try:
    df = pd.read_sql(
        "SELECT * FROM predictions",
        conn
    )

    total_predictions = len(df)

    avg_cost = (
        round(df["predicted_cost"].mean(), 2)
        if total_predictions > 0
        else 0
    )

    high_risk = (
        len(df[df["predicted_cost"] > 15000])
        if total_predictions > 0
        else 0
    )

    low_risk = (
        len(df[df["predicted_cost"] < 5000])
        if total_predictions > 0
        else 0
    )

except:
    total_predictions = 0
    avg_cost = 0
    high_risk = 0
    low_risk = 0
    df = pd.DataFrame()

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Predictions",
    total_predictions
)

col2.metric(
    "Average Cost",
    f"${avg_cost}"
)

col3.metric(
    "High Risk Users",
    high_risk
)

col4.metric(
    "Low Risk Users",
    low_risk
)

st.divider()

# Recent Predictions
st.subheader("Recent Predictions")

if not df.empty:

    st.dataframe(
        df.sort_values(
            by="id",
            ascending=False
        ),
        use_container_width=True
    )

else:
    st.info(
        "No predictions available yet."
    )