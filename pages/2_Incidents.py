import streamlit as st
from app.data.incidents import (
    get_all_incidents, get_incident,
    create_incident, update_incident, delete_incident
)


if not st.session_state.get("logged_in", False):
    st.stop()

st.title("Cyber Incidents")

# Show all incidents
st.subheader("All Incidents")
df = get_all_incidents()
st.dataframe(df, use_container_width=True)

st.subheader("Add New Incident")
with st.form("create_form"):
    title = st.text_input("Title")
    date = st.text_input("Date")
    affiliations = st.text_input("Affiliations")
    description = st.text_area("Description")
    response = st.text_area("Response")
    victims = st.text_input("Victims")
    sponsor = st.text_input("Sponsor")
    type_ = st.text_input("Type")
    category = st.text_input("Category")
    source1 = st.text_input("Source 1")
    source2 = st.text_input("Source 2")
    source3 = st.text_input("Source 3")
    submitted = st.form_submit_button("Add Incident")
    if submitted:
        create_incident(title, date, affiliations, description, response,
                        victims, sponsor, type_, category,
                        source1, source2, source3)
        st.success("Incident added successfully!")
        st.experimental_rerun()

st.subheader("Update Incident Description")
with st.form("update_form"):
    title_upd = st.text_input("Title of incident to update")
    description_upd = st.text_area("New Description")
    updated = st.form_submit_button("Update Incident")
    if updated:
        update_incident(title_upd, description_upd)
        st.success("Incident updated successfully!")
        st.experimental_rerun()

st.subheader("Delete Incident")
with st.form("delete_form"):
    title_del = st.text_input("Title of incident to delete")
    deleted = st.form_submit_button("Delete Incident")
    if deleted:
        delete_incident(title_del)
        st.success("Incident deleted successfully!")
        st.experimental_rerun()

st.subheader("Search Incident by Title")
search_title = st.text_input("Enter title to search")
if search_title:
    result = get_incident(search_title)
    st.dataframe(result, use_container_width=True)
