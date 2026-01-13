import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password=''
    )
    if connection.is_connected():
        cursor = connection.cursor()
        cursor.execute("SHOW DATABASES")
        dbs = [d[0] for d in cursor.fetchall()]
        print("Databases:", dbs)
        
        if 'pleidess_db' in dbs:
            connection.database = 'pleidess_db'
            cursor.execute("SHOW TABLES")
            tables = [t[0] for t in cursor.fetchall()]
            print("Tables in pleidess_db:")
            for t in tables:
                print(f"- {t}")
        else:
            print("pleidess_db not found")

except Error as e:
    print(f"Error: {e}")
finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()
