import pymysql

print("Testing MySQL Connection (127.0.0.1)...")
try:
    conn = pymysql.connect(
        host='127.0.0.1', 
        user='root', 
        password='Barani@2311', 
        database='pleidess_db'
    )
    print("✅ Connection successful!")
    conn.close()
except Exception as e:
    print(f"❌ Connection Error: {e}")
