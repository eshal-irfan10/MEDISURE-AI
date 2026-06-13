import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Analytics",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Insurance Analytics")

conn = sqlite3.connect(
    "database/insurance.db",
    check_same_thread=False
)

try:
    df = pd.read_sql(
        "SELECT * FROM predictions",
        conn
    )

except:
    df = pd.DataFrame()

if df.empty:
    st.warning(
        "No prediction data available."
    )
    st.stop()

# Cost Distribution
st.subheader("Insurance Cost Distribution")

fig1 = px.histogram(
    df,
    x="predicted_cost",
    nbins=20,
    title="Predicted Insurance Cost Distribution"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# Gender Analysis
st.subheader("Gender Analysis")

fig2 = px.pie(
    df,
    names="sex",
    title="Male vs Female Predictions"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# Smoker Analysis
st.subheader("Smoker Analysis")

fig3 = px.bar(
    df.groupby("smoker")["predicted_cost"]
    .mean()
    .reset_index(),
    x="smoker",
    y="predicted_cost",
    title="Average Cost by Smoker Status"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# Region Analysis
st.subheader("Region Analysis")

fig4 = px.bar(
    df.groupby("region")["predicted_cost"]
    .mean()
    .reset_index(),
    x="region",
    y="predicted_cost",
    title="Average Cost by Region"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

# BMI vs Cost
if "bmi" in df.columns:

    st.subheader("BMI vs Insurance Cost")

    fig5 = px.scatter(
        df,
        x="bmi",
        y="predicted_cost",
        color="smoker",
        title="BMI vs Insurance Cost"
    )

    st.plotly_chart(
        fig5,
        use_container_width=True
    )