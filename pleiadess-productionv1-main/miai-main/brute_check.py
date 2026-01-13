
import pymysql
import sys

# Windows console encoding fix attempt, or just use ASCII
try:
    sys.stdout.reconfigure(encoding='utf-8')
except:
    pass

passwords = ['', 'root', 'admin', 'password', '123456', 'Barani@2311']
user = 'root'

print(f"Testing access for user '{user}'...")
for pwd in passwords:
    try:
        conn = pymysql.connect(host='localhost', user=user, password=pwd, connect_timeout=1)
        print(f"SUCCESS! Password is: '{pwd}'")
        conn.close()
        break
    except Exception as e:
        print(f"Failed with '{pwd}': {e}")
