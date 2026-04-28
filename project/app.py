import streamlit as st
from user_view import login_view, home_view, add_user_view, payment_view, settings_view

st.set_page_config(page_title="MVC App", layout="centered")

# Session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ─────────────────────────────
# LOGIN PAGE FIRST
# ─────────────────────────────
if not st.session_state.logged_in:
    login_view()

# ─────────────────────────────
# AFTER LOGIN
# ─────────────────────────────
else:
    st.sidebar.title(f"👤 {st.session_state.username}")

    menu = st.sidebar.radio("Menu", ["Home", "Add User", "Payment", "Settings"])

    if menu == "Home":
        home_view()

    elif menu == "Add User":
        add_user_view()

    elif menu == "Payment":
            payment_view()

    elif menu == "Settings":
           settings_view()

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()
