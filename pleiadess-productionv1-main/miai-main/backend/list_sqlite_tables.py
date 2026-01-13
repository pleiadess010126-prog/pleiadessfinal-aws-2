import sqlite3
import os

try:
    conn = sqlite3.connect('pleidess.db')
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print("---SQLITE_TABLES---")
    for t in tables:
        print(t[0])
    print("---END_SQLITE_TABLES---")
    conn.close()
except Exception as e:
    print(f"Error: {e}")
