import streamlit as st
from app.data.auth import verify_login

st.set_page_config(page_title="Login", layout="centered")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "users" not in st.session_state:
    # simple memory user storage
    # default user for demo
    st.session_state.users = {
        "admin": "1234"
    }


st.title("Authentication")


tab_login, tab_register = st.tabs(["Login", "Register"])


with tab_login:
    st.subheader("Login")

    username = st.text_input("Username", key="login_username")
    password = st.text_input("Password", type="password", key="login_password")

    if st.button("Log in"):
        # check against stored users
        if username in st.session_state.users and st.session_state.users[username] == password:
            st.session_state.logged_in = True
            st.success("Login successful")
            st.switch_page("pages/1_Dashboard.py")
        else:
            st.error("Invalid username or password")


with tab_register:
    st.subheader("Register")

    new_username = st.text_input("Choose a username", key="register_username")
    new_password = st.text_input("Choose a password", type="password", key="register_password")
    confirm_password = st.text_input("Confirm password", type="password", key="register_confirm")

    if st.button("Create account"):
        if not new_username or not new_password:
            st.warning("Please fill in all fields")
        elif new_password != confirm_password:
            st.error("Passwords do not match")
        elif new_username in st.session_state.users:
            st.error("Username already exists")
        else:
            st.session_state.users[new_username] = new_password
            st.success("Account created successfully")
            st.info("You can now log in from the Login tab")
