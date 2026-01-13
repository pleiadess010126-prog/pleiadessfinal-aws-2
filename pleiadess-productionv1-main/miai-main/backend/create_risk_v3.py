"""
Create Risk Tables with risk_ prefix to avoid locks
"""
import sys
import os
sys.path.append(os.getcwd())

from sqlalchemy import create_engine, text
from app.core.config import settings

def run():
    engine = create_engine(settings.DATABASE_URL)
    
    table_sqls = {
        "risk_escrow": """
            CREATE TABLE IF NOT EXISTS risk_escrow (
                id INT AUTO_INCREMENT PRIMARY KEY,
                campaign_id INT,
                influencer_id INT,
                agreed_amount DECIMAL(12,2),
                status VARCHAR(50) DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            ) ENGINE=InnoDB
        """,
        "risk_disputes": """
            CREATE TABLE IF NOT EXISTS risk_disputes (
                id INT AUTO_INCREMENT PRIMARY KEY,
                campaign_id INT,
                raised_by_id INT,
                against_id INT,
                reason VARCHAR(100),
                description TEXT,
                status VARCHAR(50) DEFAULT 'open',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            ) ENGINE=InnoDB
        """,
        "risk_posting_requirements": """
            CREATE TABLE IF NOT EXISTS risk_posting_requirements (
                id INT AUTO_INCREMENT PRIMARY KEY,
                campaign_id INT,
                min_posting_days INT DEFAULT 7,
                verification_status VARCHAR(50) DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            ) ENGINE=InnoDB
        """
    }

    with engine.begin() as conn:
        for name, sql in table_sqls.items():
            print(f"Creating {name}...")
            conn.execute(text(sql))
            print(f"Success: {name}")

if __name__ == "__main__":
    run()
