from database.connection import get_connection
def add_review(customer_id, property_id, rating, comment):
    conn = get_connection()
    cursor = conn.cursor()
    query = """
    INSERT INTO reviews
    (customer_id, property_id, rating, comment, review_date)
    VALUES (%s, %s, %s, %s, CURDATE())
    """
    values = (customer_id, property_id, rating, comment)
    cursor.execute(query, values)
    review_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return review_id
