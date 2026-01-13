
import pymysql
import sys

def test_connection(password, name):
    print(f"Testing connection with {name} (password='{password}')...")
    try:
        connection = pymysql.connect(
            host='localhost',
            port=3306,
            user='root',
            password=password,
            charset='utf8mb4'
        )
        print(f"✅ SUCCESS: Connection with {name} worked!")
        connection.close()
        return True
    except Exception as e:
        print(f"❌ FAILED: Connection with {name} failed. Error: {e}")
        return False

print("--- Testing Database Connections ---")
success_empty = test_connection("", "Empty Password")
success_env = test_connection("Barani@2311", "Env Password (Barani@2311)")

if success_empty:
    print("\nResult: The database accepts an EMPTY password.")
elif success_env:
    print("\nResult: The database accepts the password 'Barani@2311'.")
else:
    print("\nResult: Neither password worked. Check if MySQL is running or if the user is different.")
