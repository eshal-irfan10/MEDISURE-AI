import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(
    page_title="Profile",
    page_icon="👤",
    layout="wide"
)

st.title("👤 User Profile")

if "user" not in st.session_state:
    st.warning("Please login first.")
    st.stop()

email = st.session_state.user

conn = sqlite3.connect(
    "database/insurance.db",
    check_same_thread=False
)

# User Info
user_df = pd.read_sql(
    f"SELECT * FROM users WHERE email='{email}'",
    conn
)

if not user_df.empty:

    user = user_df.iloc[0]

    st.subheader("Account Information")

    col1, col2 = st.columns(2)

    with col1:
        st.info(f"Name: {user['name']}")

    with col2:
        st.info(f"Email: {user['email']}")

# Prediction Stats
pred_df = pd.read_sql(
    f"SELECT * FROM predictions WHERE user_email='{email}'",
    conn
)

st.subheader("Prediction Statistics")

total_predictions = len(pred_df)

avg_cost = (
    round(pred_df["predicted_cost"].mean(), 2)
    if total_predictions > 0
    else 0
)

col1, col2 = st.columns(2)

col1.metric(
    "Total Predictions",
    total_predictions
)

col2.metric(
    "Average Insurance Cost",
    f"${avg_cost}"
)

if not pred_df.empty:

    st.subheader("Your Prediction History")

    st.dataframe(
        pred_df,
        use_container_width=True
    )