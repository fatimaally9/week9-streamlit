import streamlit as st
import pandas as pd
from app.data.datasets import get_all_datasets
from app.data.incidents import get_all_incidents
from app.data.tickets import get_all_tickets

if not st.session_state.get("logged_in", False):
    st.stop()

st.title("Analytics Dashboard")


st.subheader("Datasets")
datasets = get_all_datasets()

if not datasets.empty:
    # Count by first column (easy)
    counts = datasets[datasets.columns[0]].value_counts()
    st.bar_chart(counts)
else:
    st.write("No datasets available.")


st.subheader("Cyber Incidents")
incidents = get_all_incidents()

if not incidents.empty:
    counts = incidents[incidents.columns[0]].value_counts()
    st.bar_chart(counts)
else:
    st.write("No incidents available.")


st.subheader("IT Tickets")
tickets = get_all_tickets()

if not tickets.empty:
    counts = tickets[tickets.columns[0]].value_counts()
    st.bar_chart(counts)
else:
    st.write("No tickets available.")
