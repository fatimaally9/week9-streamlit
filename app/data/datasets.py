import pandas as pd
from app.data.db import connect_database

# CREATE
def create_dataset(cord_uid, paper_url, paper_title, dataset_url,
                   dataset_name, alternate_name, description,
                   author_list, last_updated, license_,
                   source_organization, doi,
                   compact_identifier, data_download):

    conn = connect_database()
    query = """
    INSERT INTO datasets_metadata
    (cord_uid, paper_url, paper_title, dataset_url, dataset_name,
     alternate_name, description, author_list, last_updated, license,
     source_organization, doi, compact_identifier, data_download)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """
    cursor = conn.cursor()
    cursor.execute(query, (
        cord_uid, paper_url, paper_title, dataset_url,
        dataset_name, alternate_name, description,
        author_list, last_updated, license_,
        source_organization, doi,
        compact_identifier, data_download
    ))
    conn.commit()
    conn.close()


# READ ALL
def get_all_datasets():
    conn = connect_database()
    df = pd.read_sql("SELECT * FROM datasets_metadata", conn)
    conn.close()
    return df


# READ ONE
def get_dataset(cord_uid):
    conn = connect_database()
    query = "SELECT * FROM datasets_metadata WHERE cord_uid = ?"
    df = pd.read_sql(query, conn, params=(cord_uid,))
    conn.close()
    return df


# UPDATE (basic)
def update_dataset(cord_uid, description):
    conn = connect_database()
    query = """
    UPDATE datasets_metadata
    SET description = ?
    WHERE cord_uid = ?
    """
    cursor = conn.cursor()
    cursor.execute(query, (description, cord_uid))
    conn.commit()
    conn.close()


# DELETE
def delete_dataset(cord_uid):
    conn = connect_database()
    query = "DELETE FROM datasets_metadata WHERE cord_uid = ?"
    cursor = conn.cursor()
    cursor.execute(query, (cord_uid,))
    conn.commit()
    conn.close()
