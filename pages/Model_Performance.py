import streamlit as st

st.set_page_config(
    page_title="Model Performance",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Model Performance")

st.metric("Model", "Random Forest Regressor")
st.metric("R² Score", "0.88")
st.metric("MAE", "2500")

st.success("Model trained successfully on Insurance Dataset.")