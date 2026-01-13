"""Check campaign details"""
from app.core.database import engine
from sqlalchemy import text

with engine.connect() as conn:
    result = conn.execute(text("SELECT id, title, description, status, budget FROM campaigns"))
    rows = result.fetchall()
    print(f"Total campaigns: {len(rows)}")
    for row in rows:
        print(f"  ID: {row[0]}")
        print(f"  Title: {row[1]}")
        print(f"  Description: {row[2][:50] if row[2] else 'None'}...")
        print(f"  Status: {row[3]}")
        print(f"  Budget: {row[4]}")
        print()
