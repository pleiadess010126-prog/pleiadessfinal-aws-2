from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

load_dotenv()

try:
    engine = create_engine(os.getenv('DATABASE_URL'))
    with engine.connect() as conn:
        print("Connected to database.")
        result = conn.execute(text('SELECT email, role, verification_status FROM users'))
        rows = result.fetchall()
        print(f"Count: {len(rows)}")
        for row in rows:
            print(f"User: {row[0]}, Role: {row[1]}, Status: {row[2]}")
except Exception as e:
    print(f"Error: {e}")
