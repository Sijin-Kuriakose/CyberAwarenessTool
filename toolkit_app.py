import streamlit as st
from password_checker.checker import check_password_strength
from two_factor_demo.otp import generate_otp
import os

st.set_page_config(page_title="Cybersecurity Awareness Toolkit", layout="centered")
st.title("🛡️ Cybersecurity Awareness Toolkit")

module = st.sidebar.selectbox("Choose a Module", [
    "Password Strength Checker",
    "Phishing Simulation Info",
    "Two-Factor Authentication Demo",
    "Keylogger Demo Info",
    "Cybersecurity Best Practices"
])

if module == "Password Strength Checker":
    st.subheader("🔑 Password Strength Checker")
    password = st.text_input("Enter a password to evaluate", type="password")
    if password:
        score, message = check_password_strength(password)
        st.write(f"**Score:** {score}/5")
        st.info(message)

elif module == "Phishing Simulation Info":
    st.subheader("🦠 Phishing Simulation (Login Page)")
    st.write("Run `fake_login_page.py` in the phishing_simulation folder to simulate a fake login page.")
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/1/1e/Phishing_Email_Sample.svg/800px-Phishing_Email_Sample.svg.png", width=500)
    st.warning("⚠️ This is for educational use only. Do not deploy this maliciously.")

elif module == "Two-Factor Authentication Demo":
    st.subheader("🔐 2FA OTP Demo")
    if st.button("Generate OTP"):
        otp = generate_otp()
        st.success(f"Your OTP is: {otp}")

elif module == "Keylogger Demo Info":
    st.subheader("🧿 Keylogger Demo")
    st.write("Run `keylogger_demo.py` separately to simulate key logging.")
    st.warning("⚠️ Educational purpose only. Don't use without user consent.")

elif module == "Cybersecurity Best Practices":
    st.subheader("🧾 Cyber Hygiene Tips")
    with open("best_practices.md", "r") as f:
        tips = f.read()
        st.markdown(tips)

