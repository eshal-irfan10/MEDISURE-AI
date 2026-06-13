import streamlit as st
from auth import signup, login

st.set_page_config(
    page_title="Medical Insurance AI",
    page_icon="🏥",
    layout="wide"
)

# ---------------- CSS ----------------

st.markdown("""
<style>

.stApp{
    background:#f8fafc;
}

.hero{
    padding:40px;
    border-radius:25px;
    background:linear-gradient(
        135deg,
        #2563eb,
        #3b82f6,
        #60a5fa
    );
    text-align:center;
    color:white;
    margin-bottom:25px;
}

.stButton button{
    width:100%;
    height:50px;
    border-radius:12px;
    font-weight:bold;
    background:#2563eb;
    color:white;
    border:none;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SESSION ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = None

# ---------------- REDIRECT ----------------

if st.session_state.logged_in:
    st.success(f"Welcome {st.session_state.user}")

    try:
        st.switch_page("pages/Dashboard.py")
    except:
        st.info("Dashboard page not found yet.")

# ---------------- HERO ----------------

st.markdown("""
<div class="hero">
    <h1>🏥 Medical Insurance AI</h1>
    <p>Predict Insurance Costs Using Machine Learning</p>
</div>
""", unsafe_allow_html=True)

# ---------------- TABS ----------------

tab1, tab2 = st.tabs(["🔐 Login", "📝 Sign Up"])

# ---------------- LOGIN ----------------

with tab1:

    st.subheader("Login")

    email = st.text_input(
        "Email",
        key="login_email"
    )

    password = st.text_input(
        "Password",
        type="password",
        key="login_password"
    )

    if st.button(
        "Login",
        key="login_btn"
    ):

        user = login(
            email,
            password
        )

        if user:

            st.session_state.logged_in = True
            st.session_state.user = email

            st.success("Login Successful!")
            st.rerun()

        else:

            st.error(
                "Invalid Credentials"
            )

# ---------------- SIGNUP ----------------

with tab2:

    st.subheader("Create Account")

    name = st.text_input(
        "Full Name",
        key="signup_name"
    )

    signup_email = st.text_input(
        "Email Address",
        key="signup_email"
    )

    signup_password = st.text_input(
        "Password",
        type="password",
        key="signup_password"
    )

    if st.button(
        "Create Account",
        key="signup_btn"
    ):

        if signup(
            name,
            signup_email,
            signup_password
        ):

            st.success(
                "Account Created Successfully!"
            )

        else:

            st.error(
                "Email Already Exists!"
            )