import streamlit as st
from user_controller import login_controller, add_user_controller

def login_view():
    st.title("🔐 Login Page")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = login_controller(username, password)

        if user:
            st.session_state.logged_in = True
            st.session_state.username = user["username"]
            st.success("Login Successful!")
            st.rerun()
        else:
            st.error("Invalid Username or Password")

def home_view():
    st.title("🏠 Home Page")
    st.write(f"Welcome, {st.session_state.username} 🎉")

def add_user_view():
    st.title("➕ Add User")

    new_username = st.text_input("New Username")
    new_password = st.text_input("New Password", type="password")

    if st.button("Add User"):
        success = add_user_controller(new_username, new_password)

        if success:
            st.success("User added successfully!")
        else:
            st.warning("All fields required")


# PAYMENT FEATURE
def payment_view():
    st.title("💳 Payment")

    st.text_input("Card Holder Name")
    st.text_input("Card Number")
    st.text_input("Expiry Date (MM/YY)")
    st.text_input("CVV", type="password")

    amount = st.number_input("Enter Amount", min_value=0.0, step=1.0)

    payment_method = st.selectbox(
        "Select Payment Method",
        ["Credit Card", "Debit Card", "UPI", "Net Banking"]
    )

    if st.button("Pay Now"):
        st.success(f"Payment of ₹{amount} successful using {payment_method}!")


# SETTINGS FEATURE
def settings_view():
    st.title("⚙️ Settings")

    st.subheader("Profile Settings")
    username = st.text_input("Username")
    email = st.text_input("Email")

    st.subheader("Preferences")
    theme = st.selectbox("Theme", ["Light", "Dark"])
    notifications = st.checkbox("Enable Notifications")

    st.subheader("Security")
    password = st.text_input("Change Password", type="password")

    if st.button("Save Settings"):
        st.success("Settings saved successfully!")