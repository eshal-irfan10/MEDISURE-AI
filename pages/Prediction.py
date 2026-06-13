import streamlit as st
import pandas as pd
import joblib
from database import save_prediction

st.set_page_config(
    page_title="Insurance Prediction",
    page_icon="🏥",
    layout="wide"
)

st.title("💰 Insurance Cost Prediction")
st.markdown("""
<div style="
padding:25px;
border-radius:25px;
background:linear-gradient(
135deg,
#06b6d4,
#3b82f6,
#6366f1
);
text-align:center;
margin-bottom:25px;
">

<h1 style="color:white;">
💰 Insurance Cost Prediction
</h1>

<p style="color:white;font-size:18px;">
AI Powered Cost Estimation Engine
</p>

</div>
""", unsafe_allow_html=True)

# Load Model
model = joblib.load("models/insurance_model.pkl")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input(
        "Age",
        min_value=18,
        max_value=100,
        value=25
    )

    sex = st.selectbox(
        "Gender",
        ["male", "female"]
    )

    bmi = st.number_input(
        "BMI",
        min_value=10.0,
        max_value=60.0,
        value=25.0
    )

with col2:

    children = st.number_input(
        "Children",
        min_value=0,
        max_value=10,
        value=0
    )

    smoker = st.selectbox(
        "Smoker",
        ["yes", "no"]
    )

    region = st.selectbox(
        "Region",
        [
            "southwest",
            "southeast",
            "northwest",
            "northeast"
        ]
    )

if st.button("Predict Insurance Cost"):

    input_data = pd.DataFrame({
        "age": [age],
        "sex": [sex],
        "bmi": [bmi],
        "children": [children],
        "smoker": [smoker],
        "region": [region]
    })

    prediction = model.predict(input_data)[0]

    st.success(
        f"Predicted Insurance Cost: ${prediction:,.2f}"
    )

    # Risk Level
    if prediction < 5000:
        risk = "🟢 Low Risk"
    elif prediction < 15000:
        risk = "🟡 Medium Risk"
    else:
        risk = "🔴 High Risk"

    st.info(f"Risk Level: {risk}")

    # Save Prediction
    if "user" in st.session_state:

        data = (
            st.session_state.user,
            age,
            sex,
            bmi,
            children,
            smoker,
            region,
            float(prediction)
        )

        save_prediction(data)

        st.success(
            "Prediction Saved Successfully!"
        )