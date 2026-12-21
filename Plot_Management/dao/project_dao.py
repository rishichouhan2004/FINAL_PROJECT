from database.connection import get_connection
def add_project(builder_id, project_name, location, description, project_status):
    conn = get_connection()
    cursor = conn.cursor()
    query = """
    INSERT INTO projects
    (builder_id, project_name, location, description, project_status)
    VALUES (%s, %s, %s, %s, %s)
    """
    values = (builder_id, project_name, location, description, project_status)
    cursor.execute(query, values)
    project_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return project_id


def get_builder_projects(builder_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT
        project_id,
        project_name,
        location,
        description,
        project_status,
        created_at
    FROM projects
    WHERE builder_id = %s
    ORDER BY project_id DESC
    """
    cursor.execute(query, (builder_id,))
    projects = cursor.fetchall()
    cursor.close()
    conn.close()
    return projects
