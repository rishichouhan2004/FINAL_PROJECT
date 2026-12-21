from database.connection import get_connection
def get_customer_site_visits(customer_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT
        sv.visit_id,
        sv.property_id,
        p.property_number,
        pr.project_name,
        pr.location,
        sv.visit_date,
        sv.visit_status,
        sv.remarks
    FROM site_visits sv
    INNER JOIN properties p
    ON sv.property_id = p.property_id
    INNER JOIN projects pr
    ON p.project_id = pr.project_id
    WHERE sv.customer_id = %s
    """
    cursor.execute(query, (customer_id,))
    visits = cursor.fetchall()
    cursor.close()
    conn.close()
    return visits
