import sqlite3
from pathlib import Path

# Path to SQLite database file
DB_PATH = Path(__file__).parent / "ecommerce.db"


def create_tables():
    """
    Creates all required database tables for the e-commerce chatbot.
    """

    # Ensure the database folder exists
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Connect to database
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # USERS table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS USERS (
            USER_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            NAME TEXT NOT NULL,
            EMAIL TEXT UNIQUE NOT NULL,
            ROLE TEXT CHECK (ROLE IN ('customer', 'manager')) NOT NULL
        )
    """)

    # PRODUCTS table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS PRODUCTS (
            PRODUCT_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            PRODUCT_NAME TEXT NOT NULL,
            CATEGORY TEXT NOT NULL,
            PRICE REAL NOT NULL,
            STOCK_QUANTITY INTEGER NOT NULL
        )
    """)

    # ORDERS table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ORDERS (
            ORDER_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            USER_ID INTEGER NOT NULL,
            ORDER_STATUS TEXT CHECK (
                ORDER_STATUS IN ('pending', 'shipped', 'delivered', 'cancelled')
            ) NOT NULL,
            ORDER_DATE TEXT NOT NULL,
            FOREIGN KEY (USER_ID) REFERENCES USERS (USER_ID)
        )
    """)

    # ORDER_ITEMS table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ORDER_ITEMS (
            ORDER_ITEM_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            ORDER_ID INTEGER NOT NULL,
            PRODUCT_ID INTEGER NOT NULL,
            QUANTITY INTEGER NOT NULL,
            ITEM_PRICE REAL NOT NULL,
            FOREIGN KEY (ORDER_ID) REFERENCES ORDERS (ORDER_ID),
            FOREIGN KEY (PRODUCT_ID) REFERENCES PRODUCTS (PRODUCT_ID)
        )
    """)

    # RETURNS table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS RETURNS (
            RETURN_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            ORDER_ID INTEGER NOT NULL,
            RETURN_REASON TEXT,
            RETURN_STATUS TEXT CHECK (
                RETURN_STATUS IN ('REQUESTED', 'PICKED', 'PROCESSING', 'REFUNDED')
            ) NOT NULL,
            FOREIGN KEY (ORDER_ID) REFERENCES ORDERS (ORDER_ID)
        )
    """)

    # Save changes and close connection
    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_tables()
    print("Database and tables created successfully.")
