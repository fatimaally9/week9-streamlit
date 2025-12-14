import pandas as pd
from app.data.db import connect_database

# CREATE
def create_incident(title, date, affiliations, description, response,
                    victims, sponsor, type_, category,
                    source1, source2, source3):

    conn = connect_database()
    query = """
    INSERT INTO cyber_incidents
    (Title, Date, Affiliations, Description, Response,
     Victims, Sponsor, Type, Category,
     Sources_1, Sources_2, Sources_3)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """
    cursor = conn.cursor()
    cursor.execute(query, (
        title, date, affiliations, description, response,
        victims, sponsor, type_, category,
        source1, source2, source3
    ))
    conn.commit()
    conn.close()


# READ ALL
def get_all_incidents():
    conn = connect_database()
    df = pd.read_sql("SELECT * FROM cyber_incidents", conn)
    conn.close()
    return df


# READ ONE
def get_incident(title):
    conn = connect_database()
    query = "SELECT * FROM cyber_incidents WHERE Title = ?"
    df = pd.read_sql(query, conn, params=(title,))
    conn.close()
    return df


# UPDATE (basic)
def update_incident(title, description):
    conn = connect_database()
    query = """
    UPDATE cyber_incidents
    SET Description = ?
    WHERE Title = ?
    """
    cursor = conn.cursor()
    cursor.execute(query, (description, title))
    conn.commit()
    conn.close()


# DELETE
def delete_incident(title):
    conn = connect_database()
    query = "DELETE FROM cyber_incidents WHERE Title = ?"
    cursor = conn
