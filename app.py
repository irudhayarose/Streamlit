import streamlit as st
from db import login_user, insert_user

st.set_page_config(page_title="User App", layout="centered")

# Session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ─────────────────────────────
# LOGIN PAGE (FIRST)
# ─────────────────────────────
if not st.session_state.logged_in:

    st.title("🔐 Login Page")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = login_user(username, password)

        if user:
            st.session_state.logged_in = True
            st.session_state.username = user["username"]
            st.success("Login Successful!")
            st.rerun()
        else:
            st.error("Invalid Username or Password")

# ─────────────────────────────
# AFTER LOGIN → HOME + FEATURES
# ─────────────────────────────
else:

    st.sidebar.title(f"👤 {st.session_state.username}")

    menu = st.sidebar.radio("Menu", ["Home", "Add User", "Feature 2", "Feature 3"])

    # 🏠 HOME
    if menu == "Home":
        st.title("🏠 Home Page")
        st.write("Welcome to the system!")

        st.info("""
        Available Features:
        - ➕ Add User (working)
        - 🎨 Feature 2 (UI)
        - 🎨 Feature 3 (UI)
        """)

    # ➕ ADD USER (WORKING)
    elif menu == "Add User":
        st.title("➕ Add New User")

        new_username = st.text_input("New Username")
        new_password = st.text_input("New Password", type="password")

        if st.button("Add User"):
            if new_username.strip() and new_password.strip():
                insert_user(new_username, new_password)
                st.success("User added successfully!")
            else:
                st.warning("All fields are required")

    # 🎨 DUMMY FEATURE 2
    elif menu == "Feature 2":
        st.title("🎨 Feature 2")
        st.write("This is just a UI demo feature.")

        st.checkbox("Option 1")
        st.slider("Select value", 0, 100)

    # 🎨 DUMMY FEATURE 3
    elif menu == "Feature 3":
        st.title("🎨 Feature 3")
        st.write("Another UI demo.")

        st.text_area("Enter text")
        st.date_input("Pick date")

    # 🚪 LOGOUT
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()