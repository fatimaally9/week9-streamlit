import streamlit as st

if not st.session_state.get("logged_in", False):
    st.stop()

st.title("Settings")
st.error("Settings page is under construction.")

