
import pymysql
import sys

def check_connection(password):
    print(f"\nArguments: Password='{password}'")
    try:
        connection = pymysql.connect(
            host='localhost',
            port=3306,
            user='root',
            password=password,
            charset='utf8mb4',
            connect_timeout=5
        )
        print("✅ SUCCESS: Connected successfully!")
        connection.close()
    except pymysql.err.OperationalError as e:
        code, message = e.args
        print(f"❌ FAIL: OperationalError {code}: {message}")
        if code == 1045:
            print("   -> Access Denied (Wrong Password)")
        elif code == 2003:
            print("   -> Can't connect to server (MySQL not running or wrong port)")
    except Exception as e:
        print(f"❌ FAIL: {type(e).__name__}: {str(e)}")

print("--- DIAGNOSTIC START ---")
check_connection("Barani@2311")
print("--- DIAGNOSTIC END ---")
