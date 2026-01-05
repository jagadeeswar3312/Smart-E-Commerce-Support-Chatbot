import sqlite3
from pathlib import Path

# Path to the SQLite database
DB_PATH = Path(__file__).parent / "ecommerce.db"


def insert_sample_data():
    """
    Inserts sample data into the e-commerce database.
    This data is used for testing and development.
    """

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # -------------------------
    # USERS
    # -------------------------
    cursor.executemany("""
        INSERT INTO USERS (NAME, EMAIL, ROLE)
        VALUES (?, ?, ?)
    """, [
        ("Ravi", "ravi@example.com", "customer"),
        ("Anita", "anita@example.com", "customer"),
        ("Raj", "raj@example.com", "manager"),
        ("Sita", "sita@example.com", "customer")
    ])

    # -------------------------
    # PRODUCTS
    # -------------------------
    cursor.executemany("""
        INSERT INTO PRODUCTS (PRODUCT_NAME, CATEGORY, PRICE, STOCK_QUANTITY)
        VALUES (?, ?, ?, ?)
    """, [
        ("Laptop", "Electronics", 80000, 10),
        ("Smartphone", "Electronics", 50000, 15),
        ("Headphones", "Accessories", 3000, 30),
        ("Coffee Maker", "Home Appliances", 12000, 8)
    ])

    # -------------------------
    # ORDERS
    # -------------------------
    cursor.executemany("""
        INSERT INTO ORDERS (USER_ID, ORDER_STATUS, ORDER_DATE)
        VALUES (?, ?, ?)
    """, [
        (1, "shipped", "2024-01-15"),
        (2, "delivered", "2024-01-16"),
        (1, "pending", "2024-01-17"),
        (4, "cancelled", "2024-01-18")
    ])

    # -------------------------
    # ORDER ITEMS
    # -------------------------
    cursor.executemany("""
        INSERT INTO ORDER_ITEMS (ORDER_ID, PRODUCT_ID, QUANTITY, ITEM_PRICE)
        VALUES (?, ?, ?, ?)
    """, [
        (1, 1, 1, 80000),
        (2, 3, 2, 6000),
        (3, 2, 1, 50000),
        (4, 4, 1, 12000)
    ])

    # -------------------------
    # RETURNS
    # -------------------------
    cursor.executemany("""
        INSERT INTO RETURNS (ORDER_ID, RETURN_REASON, RETURN_STATUS)
        VALUES (?, ?, ?)
    """, [
        (2, "Defective item", "PROCESSING")
    ])

    conn.commit()
    conn.close()


if __name__ == "__main__":
    insert_sample_data()
    print("Sample data inserted successfully.")
