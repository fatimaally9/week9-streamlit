import streamlit as st
from app.data.tickets import (
    get_all_tickets, get_ticket,
    create_ticket, update_ticket, delete_ticket
)

# Only allow access if logged in
if not st.session_state.get("logged_in", False):
    st.stop()

st.title("IT Tickets")

# Show all tickets
st.subheader("All Tickets")
df = get_all_tickets()
st.dataframe(df, use_container_width=True)

st.subheader("Add New Ticket")
with st.form("create_form"):
    customer_input = st.text_area("Customer Input")
    category = st.text_input("Category")
    ticket_type = st.text_input("Ticket Type")
    possible_resolution = st.text_area("Possible Resolution")
    submitted = st.form_submit_button("Add Ticket")
    if submitted:
        create_ticket(customer_input, category, ticket_type, possible_resolution)
        st.success("Ticket added successfully!")
        st.experimental_rerun()

st.subheader("Update Ticket Resolution")
with st.form("update_form"):
    customer_input_upd = st.text_area("Customer Input of ticket to update")
    possible_resolution_upd = st.text_area("New Possible Resolution")
    updated = st.form_submit_button("Update Ticket")
    if updated:
        update_ticket(customer_input_upd, possible_resolution_upd)
        st.success("Ticket updated successfully!")
        st.experimental_rerun()

st.subheader("Delete Ticket")
with st.form("delete_form"):
    customer_input_del = st.text_area("Customer Input of ticket to delete")
    deleted = st.form_submit_button("Delete Ticket")
    if deleted:
        delete_ticket(customer_input_del)
        st.success("Ticket deleted successfully!")
        st.experimental_rerun()

st.subheader("Search Ticket by Customer Input")
search_input = st.text_area("Enter Customer Input to search")
if search_input:
    result = get_ticket(search_input)
    st.dataframe(result, use_container_width=True)
