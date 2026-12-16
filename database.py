import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

# Database configuration
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")


# Database Connection Function
def get_connection():

    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT
    )

    return conn


# Test Connection
def test_connection():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("SELECT version();")

    print("Connected successfully!")
    print(cur.fetchone())

    cur.close()
    conn.close()
    
    
    
