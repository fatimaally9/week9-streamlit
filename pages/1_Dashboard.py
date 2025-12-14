import streamlit as st

if not st.session_state.get("logged_in", False):
    st.error("Please login first")
    st.stop()

st.set_page_config(layout="wide")
st.title("Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Users", 12)
col2.metric("Incidents", 8)
col3.metric("Tickets", 5)

st.success("Dashboard loaded successfully")

if st.button("Log out"):
    st.session_state.logged_in = False
    st.switch_page("Home.py")
