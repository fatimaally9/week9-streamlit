import pandas as pd
from app.data.db import connect_database

# CREATE
def create_ticket(customer_input, category, ticket_type, possible_resolution):
    conn = connect_database()
    query = """
    INSERT INTO it_tickets
    (Customer_Input, Category, Ticket_Type, Possible_Resolution)
    VALUES (?, ?, ?, ?)
    """
    cursor = conn.cursor()
    cursor.execute(query, (
        customer_input, category, ticket_type, possible_resolution
    ))
    conn.commit()
    conn.close()


# READ ALL
def get_all_tickets():
    conn = connect_database()
    df = pd.read_sql("SELECT * FROM it_tickets", conn)
    conn.close()
    return df


# READ ONE
def get_ticket(customer_input):
    conn = connect_database()
    query = "SELECT * FROM it_tickets WHERE Customer_Input = ?"
    df = pd.read_sql(query, conn, params=(customer_input,))
    conn.close()
    return df


# UPDATE (basic)
def update_ticket(customer_input, possible_resolution):
    conn = connect_database()
    query = """
    UPDATE it_tickets
    SET Possible_Resolution = ?
    WHERE Customer_Input = ?
    """
    cursor = conn.cursor()
    cursor.execute(query, (possible_resolution, customer_input))
    conn.commit()
    conn.close()


# DELETE
def delete_ticket(customer_input):
    conn = connect_database()
    query = "DELETE FROM it_tickets WHERE Customer_Input = ?"
    cursor = conn.cursor()
    cursor.execute(query, (customer_input,))
    conn.commit()
    conn.close()
