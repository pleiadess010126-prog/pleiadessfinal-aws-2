"""
Create Risk Mitigation Tables - Version 2
- Escrow Payments
- Disputes
- Content Posting Requirements
"""
import sys
import os
sys.path.append(os.getcwd())

from sqlalchemy import create_engine, text
from app.core.config import settings

def run():
    print(f"Connecting to: {settings.DATABASE_URL}")
    engine = create_engine(settings.DATABASE_URL)
    
    table_sqls = {
        "escrow_payments": """
            CREATE TABLE IF NOT EXISTS escrow_payments (
                id INT AUTO_INCREMENT PRIMARY KEY,
                campaign_id INT NOT NULL,
                influencer_campaign_id INT NOT NULL,
                advertiser_id INT NOT NULL,
                influencer_id INT NOT NULL,
                agreed_amount DECIMAL(12,2) NOT NULL,
                platform_fee DECIMAL(12,2) DEFAULT 0,
                influencer_amount DECIMAL(12,2) NOT NULL,
                status VARCHAR(50) DEFAULT 'pending',
                funded_at TIMESTAMP NULL,
                released_at TIMESTAMP NULL,
                refunded_at TIMESTAMP NULL,
                proof_approved TIMESTAMP NULL,
                min_posting_period_end TIMESTAMP NULL,
                auto_release_at TIMESTAMP NULL,
                funding_transaction_id VARCHAR(100),
                release_transaction_id VARCHAR(100),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (campaign_id) REFERENCES campaigns(id) ON DELETE CASCADE,
                FOREIGN KEY (influencer_campaign_id) REFERENCES influencer_campaigns(id) ON DELETE CASCADE,
                FOREIGN KEY (advertiser_id) REFERENCES users(id),
                FOREIGN KEY (influencer_id) REFERENCES users(id)
            ) ENGINE=InnoDB
        """,
        "disputes": """
            CREATE TABLE IF NOT EXISTS disputes (
                id INT AUTO_INCREMENT PRIMARY KEY,
                escrow_id INT NOT NULL,
                campaign_id INT NOT NULL,
                raised_by_id INT NOT NULL,
                against_id INT NOT NULL,
                reason VARCHAR(100) NOT NULL,
                description TEXT NOT NULL,
                evidence_urls TEXT,
                status VARCHAR(50) DEFAULT 'open',
                assigned_admin_id INT,
                resolution_notes TEXT,
                resolution_amount DECIMAL(12,2),
                resolved_at TIMESTAMP NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (campaign_id) REFERENCES campaigns(id),
                FOREIGN KEY (raised_by_id) REFERENCES users(id),
                FOREIGN KEY (against_id) REFERENCES users(id)
            ) ENGINE=InnoDB
        """,
        "content_posting_requirements": """
            CREATE TABLE IF NOT EXISTS content_posting_requirements (
                id INT AUTO_INCREMENT PRIMARY KEY,
                campaign_id INT NOT NULL,
                influencer_campaign_id INT NOT NULL,
                min_posting_days INT DEFAULT 7,
                must_include_tags TEXT,
                must_mention_brand VARCHAR(100),
                last_verified_at TIMESTAMP NULL,
                verification_status VARCHAR(50) DEFAULT 'pending',
                violation_reason TEXT,
                posting_deadline TIMESTAMP NULL,
                content_must_stay_until TIMESTAMP NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (campaign_id) REFERENCES campaigns(id) ON DELETE CASCADE,
                FOREIGN KEY (influencer_campaign_id) REFERENCES influencer_campaigns(id) ON DELETE CASCADE
            ) ENGINE=InnoDB
        """
    }

    with engine.begin() as conn:
        for name, sql in table_sqls.items():
            try:
                print(f"Processing table: {name}...")
                conn.execute(text(sql))
                print(f"Success: {name}")
            except Exception as e:
                print(f"Error creating {name}: {e}")

if __name__ == "__main__":
    run()
