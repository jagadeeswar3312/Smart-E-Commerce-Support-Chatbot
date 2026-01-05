import sqlite3
from pathlib import Path

# Path to the SQLite database
DB_PATH = Path(__file__).resolve().parent / "ecommerce.db"


# =========================
# USERS
# =========================
def get_all_users():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT USER_ID, NAME, EMAIL, ROLE
        FROM USERS
    """)

    result = cursor.fetchall()
    conn.close()
    return result


# =========================
# CUSTOMER: ORDERS
# =========================
def get_orders_by_user(user_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT ORDER_ID, ORDER_STATUS, ORDER_DATE
        FROM ORDERS
        WHERE USER_ID = ?
        ORDER BY ORDER_DATE DESC
    """, (user_id,))

    result = cursor.fetchall()
    conn.close()
    return result


def get_last_order_by_user(user_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT ORDER_ID, ORDER_STATUS, ORDER_DATE
        FROM ORDERS
        WHERE USER_ID = ?
        ORDER BY ORDER_DATE DESC
        LIMIT 1
    """, (user_id,))

    result = cursor.fetchone()
    conn.close()
    return result


# =========================
# CUSTOMER: PRODUCT DETAILS
# =========================
def get_order_product_details(user_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            O.ORDER_ID,
            P.PRODUCT_NAME,
            P.CATEGORY,
            OI.QUANTITY,
            OI.ITEM_PRICE
        FROM ORDERS O
        JOIN ORDER_ITEMS OI ON O.ORDER_ID = OI.ORDER_ID
        JOIN PRODUCTS P ON OI.PRODUCT_ID = P.PRODUCT_ID
        WHERE O.USER_ID = ?
    """, (user_id,))

    result = cursor.fetchall()
    conn.close()
    return result


def get_product_availability_by_user_orders(user_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            P.PRODUCT_NAME,
            P.STOCK_QUANTITY
        FROM ORDERS O
        JOIN ORDER_ITEMS OI ON O.ORDER_ID = OI.ORDER_ID
        JOIN PRODUCTS P ON OI.PRODUCT_ID = P.PRODUCT_ID
        WHERE O.USER_ID = ?
    """, (user_id,))

    result = cursor.fetchall()
    conn.close()
    return result


# =========================
# CUSTOMER: RETURNS & REFUNDS
# =========================
def get_returned_orders_by_user(user_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            O.ORDER_ID,
            R.RETURN_REASON,
            R.RETURN_STATUS
        FROM ORDERS O
        JOIN RETURNS R ON O.ORDER_ID = R.ORDER_ID
        WHERE O.USER_ID = ?
    """, (user_id,))

    result = cursor.fetchall()
    conn.close()
    return result


# =========================
# CUSTOMER: PAYMENTS
# =========================
def get_total_spent_by_user(user_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(OI.ITEM_PRICE * OI.QUANTITY)
        FROM ORDERS O
        JOIN ORDER_ITEMS OI ON O.ORDER_ID = OI.ORDER_ID
        WHERE O.USER_ID = ?
    """, (user_id,))

    total = cursor.fetchone()[0]
    conn.close()
    return total or 0


def get_last_order_amount(user_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(OI.ITEM_PRICE * OI.QUANTITY)
        FROM ORDER_ITEMS OI
        WHERE OI.ORDER_ID = (
            SELECT ORDER_ID
            FROM ORDERS
            WHERE USER_ID = ?
            ORDER BY ORDER_DATE DESC
            LIMIT 1
        )
    """, (user_id,))

    amount = cursor.fetchone()[0]
    conn.close()
    return amount or 0


# =========================
# MANAGER: DASHBOARD
# =========================
def get_pending_orders():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT ORDER_ID, USER_ID, ORDER_STATUS, ORDER_DATE
        FROM ORDERS
        WHERE ORDER_STATUS = 'pending'
    """)

    result = cursor.fetchall()
    conn.close()
    return result


def get_all_returned_orders():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            R.RETURN_ID,
            O.ORDER_ID,
            U.NAME,
            R.RETURN_REASON,
            R.RETURN_STATUS
        FROM RETURNS R
        JOIN ORDERS O ON R.ORDER_ID = O.ORDER_ID
        JOIN USERS U ON O.USER_ID = U.USER_ID
    """)

    result = cursor.fetchall()
    conn.close()
    return result
