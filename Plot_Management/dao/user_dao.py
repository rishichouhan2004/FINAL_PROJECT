
from database.connection import get_connection

def add_user(full_name, email, password, phone, address, role, company_name):
    conn = get_connection()
    cursor = conn.cursor()
    query = """
    INSERT INTO users
    (full_name, email, password, phone, address, role, company_name)
    VALUES (%s, %s, %s, %s, %s, %s, %s) """
    values = (full_name, email, password, phone, address, role, company_name)
    cursor.execute(query, values)
    user_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return user_id

def get_user_by_email(email):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM users WHERE email = %s"
    cursor.execute(query, (email,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()
    return user
