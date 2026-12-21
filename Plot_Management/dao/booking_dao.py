from database.connection import get_connection
def get_property_by_id(property_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT property_id, price, property_status
    FROM properties
    WHERE property_id = %s
    """
    cursor.execute(query, (property_id,))
    property_data = cursor.fetchone()
    cursor.close()
    conn.close()
    return property_data


def add_booking(customer_id, property_id, booking_amount):
    conn = get_connection()
    conn.autocommit = False
    cursor = conn.cursor()
    query = """
    SELECT property_status
    FROM properties
    WHERE property_id = %s
    FOR UPDATE
    """
    cursor.execute(query, (property_id,))
    property_data = cursor.fetchone()
    if property_data is None or property_data[0] != "Available":
        conn.rollback()
        cursor.close()
        conn.close()
        return None
    query = """
    INSERT INTO bookings
    (customer_id, property_id, booking_date, booking_amount, booking_status)
    VALUES (%s, %s, CURDATE(), %s, %s)
    """
    values = (
        customer_id,
        property_id,
        booking_amount,
        "Pending"
    )
    cursor.execute(query, values)
    booking_id = cursor.lastrowid
    query = """
    UPDATE properties
    SET property_status = 'Booked'
    WHERE property_id = %s
    """
    cursor.execute(query, (property_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return booking_id

def get_customer_bookings(customer_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT
        b.booking_id,
        b.booking_date,
        b.booking_amount,
        b.booking_status,
        p.property_number,
        p.property_type,
        p.price,
        pr.project_name,
        pr.location
    FROM bookings b
    INNER JOIN properties p
    ON b.property_id = p.property_id
    INNER JOIN projects pr
    ON p.project_id = pr.project_id
    WHERE b.customer_id = %s
    ORDER BY b.booking_id DESC
    """
    cursor.execute(query, (customer_id,))
    bookings = cursor.fetchall()
    cursor.close()
    conn.close()
    return bookings


def get_customer_payment_history(customer_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT
        pay.payment_id,
        pay.payment_amount,
        pay.payment_date,
        pay.payment_method,
        pay.payment_status,
        b.booking_id,
        p.property_number
    FROM payments pay
    INNER JOIN bookings b
    ON pay.booking_id = b.booking_id
    INNER JOIN properties p
    ON b.property_id = p.property_id
    WHERE b.customer_id = %s
    ORDER BY pay.payment_id DESC
    """
    cursor.execute(query, (customer_id,))
    payments = cursor.fetchall()
    cursor.close()
    conn.close()
    return payments


def get_all_bookings():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT
            b.booking_id,
            b.booking_date,
            b.booking_amount,
            b.booking_status,
            u.full_name AS customer_name,
            u.email AS customer_email,
            p.property_number,
            p.property_type,
            p.price AS property_price,
            pr.project_name,
            pr.location
        FROM bookings b
        JOIN users u ON b.customer_id = u.user_id
        JOIN properties p ON b.property_id = p.property_id
        JOIN projects pr ON p.project_id = pr.project_id
        ORDER BY b.booking_id DESC
    """
    cursor.execute(query)
    bookings = cursor.fetchall()
    cursor.close()
    conn.close()
    return bookings


def get_pending_bookings():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT
            b.booking_id,
            b.booking_date,
            b.booking_amount,
            b.booking_status,
            u.full_name AS customer_name,
            p.property_number,
            p.property_type,
            pr.project_name
        FROM bookings b
        JOIN users u ON b.customer_id = u.user_id
        JOIN properties p ON b.property_id = p.property_id
        JOIN projects pr ON p.project_id = pr.project_id
        WHERE b.booking_status = 'Pending'
        ORDER BY b.booking_id
    """
    cursor.execute(query)
    bookings = cursor.fetchall()
    cursor.close()
    conn.close()
    return bookings


def update_booking_status(booking_id, action):
    conn = get_connection()
    conn.autocommit = False
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT property_id, booking_status FROM bookings WHERE booking_id = %s FOR UPDATE",
        (booking_id,)
    )
    booking = cursor.fetchone()
    if not booking or booking["booking_status"] != "Pending":
        conn.rollback()
        cursor.close()
        conn.close()
        return False
    property_id = booking["property_id"]
    if action == "Approve":
        booking_status = "Approved"
        property_status = "Booked"
    elif action == "Reject":
        booking_status = "Rejected"
        property_status = "Available"
    else:
        conn.rollback()
        cursor.close()
        conn.close()
        return False
    cursor.execute(
        "UPDATE bookings SET booking_status = %s WHERE booking_id = %s",
        (booking_status, booking_id)
    )
    cursor.execute(
        "UPDATE properties SET property_status = %s WHERE property_id = %s",
        (property_status, property_id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return True

def get_dashboard_summary():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT
            (SELECT COUNT(*) FROM users WHERE role = 'Customer')
            AS total_customers,

            (SELECT COUNT(*) FROM users WHERE role = 'Builder')
            AS total_builders,

            (SELECT COUNT(*) FROM projects)
            AS total_projects,

            (SELECT COUNT(*) FROM properties)
            AS total_properties,

            (SELECT COUNT(*) FROM bookings)
            AS total_bookings,

            (SELECT COUNT(*) FROM bookings WHERE booking_status = 'Pending')
            AS pending_bookings,

            (SELECT COUNT(*) FROM bookings WHERE booking_status = 'Approved')
            AS approved_bookings,

            (SELECT COUNT(*) FROM bookings WHERE booking_status = 'Rejected')
            AS rejected_bookings
    """
    cursor.execute(query)
    summary = cursor.fetchone()
    cursor.close()
    conn.close()
    return summary
