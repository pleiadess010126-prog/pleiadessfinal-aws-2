import sqlite3

def check_columns():
    conn = sqlite3.connect('miai.db')
    cursor = conn.cursor()
    cursor.execute("PRAGMA table_info(influencer_campaigns)")
    columns = [row[1] for row in cursor.fetchall()]
    print(f"Columns in influencer_campaigns: {columns}")
    conn.close()

if __name__ == "__main__":
    check_columns()
