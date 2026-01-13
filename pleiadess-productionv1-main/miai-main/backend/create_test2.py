from sqlalchemy import create_engine, text
from app.core.config import settings

engine = create_engine(settings.DATABASE_URL)
with engine.connect() as conn:
    conn.execute(text("CREATE TABLE IF NOT EXISTS risk_escrow (id INT PRIMARY KEY)"))
    conn.commit()
    print("Created risk_escrow")
