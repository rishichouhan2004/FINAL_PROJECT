from database.connection import get_connection
def add_property(project_id, property_type, property_number, price, area_sqft):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO properties
    (project_id, property_type, property_number, price, area_sqft, property_status)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    values = (
        project_id,
        property_type,
        property_number,
        price,
        area_sqft,
        "Available"
    )
    cursor.execute(query, values)
    property_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return property_id


def get_available_properties():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT
        p.property_id,
        p.project_id,
        pr.project_name,
        pr.location,
        p.property_type,
        p.property_number,
        p.price,
        p.area_sqft,
        p.property_status
    FROM properties p
    INNER JOIN projects pr
    ON p.project_id = pr.project_id
    WHERE p.property_status = 'Available'
    """
    cursor.execute(query)
    properties = cursor.fetchall()
    cursor.close()
    conn.close()
    return properties


def get_builder_properties(builder_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        p.property_id,
        p.project_id,
        pr.project_name,
        p.property_type,
        p.property_number,
        p.price,
        p.area_sqft,
        p.property_status
    FROM properties p
    INNER JOIN projects pr
    ON p.project_id = pr.project_id
    WHERE pr.builder_id = %s
    ORDER BY p.property_id DESC
    """

    cursor.execute(query, (builder_id,))
    properties = cursor.fetchall()

    cursor.close()
    conn.close()

    return properties
