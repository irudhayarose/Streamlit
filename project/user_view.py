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

def feature2_view():
    st.title("🎨 Feature 2")
    st.checkbox("Option")
    st.slider("Value", 0, 100)

def feature3_view():
    st.title("🎨 Feature 3")
    st.text_area("Enter text")
    st.date_input("Select date")