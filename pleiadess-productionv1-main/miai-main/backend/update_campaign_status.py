"""Update campaign status to active"""
from app.core.database import engine
from sqlalchemy import text

with engine.connect() as conn:
    # Check current status
    result = conn.execute(text("SELECT id, title, status FROM campaigns"))
    rows = result.fetchall()
    print("Current campaigns:")
    for row in rows:
        print(f"  ID={row[0]}, Title={row[1]}, Status={row[2]}")
    
    # Update all draft campaigns to active
    conn.execute(text("UPDATE campaigns SET status = 'active' WHERE status = 'draft'"))
    conn.commit()
    print("\nUpdated all draft campaigns to active!")
    
    # Verify
    result = conn.execute(text("SELECT id, title, status FROM campaigns"))
    rows = result.fetchall()
    print("\nUpdated campaigns:")
    for row in rows:
        print(f"  ID={row[0]}, Title={row[1]}, Status={row[2]}")
