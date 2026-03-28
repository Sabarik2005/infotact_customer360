import mysql.connector
import pandas as pd

def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sabari@2005",
        database="consumer360"
    )
    return conn


def create_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            invoice_id VARCHAR(20),
            customer_id VARCHAR(20),
            purchase_date DATETIME,
            amount INT,
            product VARCHAR(100),
            region VARCHAR(50),
            quantity INT
        )
    """)

    df = pd.read_csv("data/retail_customers.csv")

    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO customers
            (invoice_id, customer_id, purchase_date, amount, product, region, quantity)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            row["invoice_id"],
            row["customer_id"],
            row["purchase_date"],
            row["amount"],
            row["product"],
            row["region"],
            row["quantity"]
        ))

    conn.commit()
    conn.close()