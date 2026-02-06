import psycopg2
from psycopg2.extras import RealDictCursor
from core.config import DATABASE_URL

def get_db_connection():
    """Establishes a connection to the PostgreSQL database."""
    try:
        conn = psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)
        return conn
    except Exception as e:
        print(f"Error connecting to database: {e}")
        raise e

def initialize_db():
    """Creates the necessary tables if they don't exist."""
    commands = [
        # Invoices table with JSONB for flexibility
        """
        CREATE TABLE IF NOT EXISTS invoices (
            id SERIAL PRIMARY KEY,
            invoice_number VARCHAR(50) UNIQUE NOT NULL,
            invoice_date DATE,
            client_name VARCHAR(255),
            seller_name VARCHAR(255),
            total_amount DECIMAL(10, 2),
            raw_json JSONB
        )
        """,
        # Items table for line-item querying
        """
        CREATE TABLE IF NOT EXISTS invoice_items (
            id SERIAL PRIMARY KEY,
            invoice_id INTEGER REFERENCES invoices(id) ON DELETE CASCADE,
            description TEXT,
            quantity DECIMAL(10, 2),
            unit_price DECIMAL(10, 2),
            total_price DECIMAL(10, 2)
        )
        """
    ]
    conn = get_db_connection()
    try:
        cur = conn.cursor()
        for command in commands:
            cur.execute(command)
        conn.commit()
        print("Database tables initialized successfully.")
    except Exception as e:
        print(f"Error initializing database: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    initialize_db()
