
import streamlit as st

from password_checker import analyze_password
from password_generator import generate_password
from security_analysis import analyze_security


# PAGE CONFIGURATION
st.set_page_config(
    page_title="SecureX | Password Analyzer",
    page_icon="🔐",
    layout="wide"
)


# CUSTOM CSS
st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #ffffff;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #8b9cff;
}

.subtitle {
    color: #a5b4cc;
    font-size: 16px;
}

.section-title {
    color: #a5b4fc;
    font-size: 23px;
    font-weight: 700;
}

div.stButton > button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: bold;
    width: 100%;
}

div.stButton > button:hover {
    border: 1px solid #a5b4fc;
    color: white;
}

[data-testid="stMetric"] {
    background-color: #172238;
    padding: 18px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown(
    '<div class="main-title">🔐 SecureX</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Advanced Password Security Analyzer</div>',
    unsafe_allow_html=True
)

st.write(
    "Evaluate password strength, detect security weaknesses "
    "and generate stronger passwords."
)

st.divider()


# NAVIGATION
analyzer_tab, generator_tab, tips_tab = st.tabs(
    ["🔍 Password Analyzer", "🔑 Password Generator", "🛡️ Security Tips"]
)


# PASSWORD ANALYZER
with analyzer_tab:

    st.markdown(
        '<div class="section-title">Password Strength Analysis</div>',
        unsafe_allow_html=True
    )

    st.caption("Use a dummy password for demonstration. Do not enter your real passwords.")

    password = st.text_input(
        "Enter password",
        type="password",
        key="analyzer_password"
    )

    if st.button("Analyze Password", key="analyze"):

        if not password:
            st.warning("Please enter a password.")

        else:

            result = analyze_password(password)
            security = analyze_security(password)

            st.divider()

            # STRENGTH RESULTS
            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Password Strength",
                    result["strength"]
                )

            with col2:
                st.metric(
                    "Strength Score",
                    f'{result["score"]} / 4'
                )

            st.progress(result["score"] / 4)

            # CHARACTERISTICS
            st.subheader("Password Characteristics")

            for check, status in result["checks"].items():

                if status:
                    st.success(check)
                else:
                    st.warning(check)

            # SECURITY ANALYSIS
            st.subheader("Security Risk Analysis")

            st.write(security["status"])

            if security["risks"]:

                for risk in security["risks"]:
                    st.error(risk)

            else:
                st.success("No obvious predictable patterns detected.")

            # RECOMMENDATIONS
            st.subheader("Security Recommendations")

            if result["suggestions"]:

                for suggestion in result["suggestions"]:
                    st.info(suggestion)

            else:
                st.success("No additional recommendations from the strength checker.")


# PASSWORD GENERATOR
with generator_tab:

    st.markdown(
        '<div class="section-title">Secure Password Generator</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Generate a random password using a cryptographically secure generator."
    )

    length = st.slider(
        "Choose password length",
        min_value=8,
        max_value=32,
        value=16
    )

    if st.button("Generate Password", key="generate"):

        st.session_state["generated_password"] = generate_password(length)

    if "generated_password" in st.session_state:

        st.subheader("Your Generated Password")

        st.code(st.session_state["generated_password"])

        st.caption(
            "Copy and save your generated password in a trusted password manager."
        )


# SECURITY TIPS
with tips_tab:

    st.markdown(
        '<div class="section-title">Password Security Awareness</div>',
        unsafe_allow_html=True
    )

    st.subheader("How to protect your accounts")

    tips = [
        "Use long and unique passwords for every account.",
        "Avoid personal information such as names and birthdays.",
        "Never reuse passwords across multiple accounts.",
        "Enable Multi-Factor Authentication (MFA).",
        "Use a trusted password manager.",
        "Avoid predictable patterns and common passwords."
    ]

    for tip in tips:
        st.success("🛡️ " + tip)


# FOOTER
st.divider()

st.caption(
    "SecureX | Advanced Password Security Analyzer | "
    "Developed using Python and Streamlit"
)
