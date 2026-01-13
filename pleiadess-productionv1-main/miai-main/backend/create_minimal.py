from sqlalchemy import create_engine, text
from app.core.config import settings

engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)
with engine.connect() as conn:
    print("Connecting...")
    conn.execute(text("CREATE TABLE IF NOT EXISTS test_risk (id INT PRIMARY KEY)"))
    conn.commit()
    print("Created test_risk")
    
    conn.execute(text("CREATE TABLE IF NOT EXISTS escrow_payments (id INT AUTO_INCREMENT PRIMARY KEY, campaign_id INT)"))
    conn.commit()
    print("Created escrow_payments")
