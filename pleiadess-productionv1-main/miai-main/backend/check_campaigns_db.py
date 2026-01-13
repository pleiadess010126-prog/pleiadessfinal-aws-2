"""Check campaigns in database"""
from app.core.database import engine
from sqlalchemy import text, inspect

# Get table columns
insp = inspect(engine)
cols = insp.get_columns('campaigns')
print("Campaign columns:")
for c in cols:
    print(f"  {c['name']} ({c['type']})")

# Get all campaigns
with engine.connect() as conn:
    result = conn.execute(text("SELECT * FROM campaigns"))
    rows = result.fetchall()
    print(f"\nTotal campaigns: {len(rows)}")
    for row in rows:
        print(f"  Row: {dict(row._mapping)}")
