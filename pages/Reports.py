import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(
    page_title="Reports",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Reports & Export")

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
    st.warning("No prediction data available.")
    st.stop()

st.subheader("Prediction Records")

st.dataframe(
    df,
    use_container_width=True
)

csv = df.to_csv(index=False)

st.download_button(
    label="⬇ Download CSV Report",
    data=csv,
    file_name="insurance_predictions.csv",
    mime="text/csv"
)