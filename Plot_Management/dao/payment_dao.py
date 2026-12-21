from database.connection import get_connection
def get_approved_bookings(customer_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT
            b.booking_id,
            b.booking_amount,
            b.booking_status,
            p.property_number,
            pr.project_name
        FROM bookings b
        JOIN properties p ON b.property_id = p.property_id
        JOIN projects pr ON p.project_id = pr.project_id
        WHERE b.customer_id = %s
        AND b.booking_status = 'Approved'
    """
    cursor.execute(query, (customer_id,))
    bookings = cursor.fetchall()
    cursor.close()
    conn.close()
    return bookings
def add_payment(booking_id, payment_amount, payment_method):
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        INSERT INTO payments
        (booking_id, payment_amount, payment_date,
         payment_method, payment_status)
        VALUES (%s, %s, CURDATE(), %s, 'Successful')
    """
    cursor.execute(
        query,
        (booking_id, payment_amount, payment_method)
    )
    payment_id = cursor.lastrowid
    conn.commit()
    cursor.close()
    conn.close()
    return payment_id


def get_total_paid_amount(booking_id):
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        SELECT COALESCE(SUM(payment_amount), 0)
        FROM payments
        WHERE booking_id = %s
        AND payment_status = 'Successful'
    """
    cursor.execute(query, (booking_id,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return float(result[0])