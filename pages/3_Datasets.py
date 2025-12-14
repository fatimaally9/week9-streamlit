import streamlit as st
from app.data.datasets import (
    get_all_datasets, get_dataset,
    create_dataset, update_dataset, delete_dataset
)

# Only allow access if logged in
if not st.session_state.get("logged_in", False):
    st.stop()

st.title("Datasets")

# Show all datasets
st.subheader("All Datasets")
df = get_all_datasets()
st.dataframe(df, use_container_width=True)

st.subheader("Add New Dataset")
with st.form("create_form"):
    cord_uid = st.text_input("CORD UID")
    paper_url = st.text_input("Paper URL")
    paper_title = st.text_input("Paper Title")
    dataset_url = st.text_input("Dataset URL")
    dataset_name = st.text_input("Dataset Name")
    alternate_name = st.text_input("Alternate Name")
    description = st.text_area("Description")
    author_list = st.text_area("Author List")
    last_updated = st.text_input("Last Updated")
    license_ = st.text_input("License")
    source_organization = st.text_input("Source Organization")
    doi = st.text_input("DOI")
    compact_identifier = st.text_input("Compact Identifier")
    data_download = st.text_input("Data Download")
    submitted = st.form_submit_button("Add Dataset")
    if submitted:
        create_dataset(cord_uid, paper_url, paper_title, dataset_url,
                       dataset_name, alternate_name, description,
                       author_list, last_updated, license_,
                       source_organization, doi,
                       compact_identifier, data_download)
        st.success("Dataset added successfully!")
        st.experimental_rerun()

st.subheader("Update Dataset Description")
with st.form("update_form"):
    cord_uid_upd = st.text_input("CORD UID of dataset to update")
    description_upd = st.text_area("New Description")
    updated = st.form_submit_button("Update Dataset")
    if updated:
        update_dataset(cord_uid_upd, description_upd)
        st.success("Dataset updated successfully!")
        st.experimental_rerun()

st.subheader("Delete Dataset")
with st.form("delete_form"):
    cord_uid_del = st.text_input("CORD UID of dataset to delete")
    deleted = st.form_submit_button("Delete Dataset")
    if deleted:
        delete_dataset(cord_uid_del)
        st.success("Dataset deleted successfully!")
        st.experimental_rerun()

st.subheader("Search Dataset by CORD UID")
search_cord_uid = st.text_input("Enter CORD UID to search")
if search_cord_uid:
    result = get_dataset(search_cord_uid)
    st.dataframe(result, use_container_width=True)
