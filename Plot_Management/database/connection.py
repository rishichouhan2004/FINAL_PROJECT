import mysql.connector
def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Rishi@2004",
        database="urbanplot",
        autocommit=True
    )
    return connection