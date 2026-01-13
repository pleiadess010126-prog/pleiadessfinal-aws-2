"""
Create Risk Mitigation Tables
- Escrow Payments
- Disputes
- Content Posting Requirements
"""
from sqlalchemy import create_engine, text
from app.core.config import settings

engine = create_engine(settings.DATABASE_URL)
conn = engine.connect()

tables = [
    # Escrow Payments Table
    """
    CREATE TABLE IF NOT EXISTS escrow_payments (
        id INT AUTO_INCREMENT PRIMARY KEY,
        campaign_id INT NOT NULL,
        influencer_campaign_id INT NOT NULL,
        advertiser_id INT NOT NULL,
        influencer_id INT NOT NULL,
        
        -- Amounts
        agreed_amount DECIMAL(12,2) NOT NULL,
        platform_fee DECIMAL(12,2) DEFAULT 0,
        influencer_amount DECIMAL(12,2) NOT NULL,
        
        -- Status
        status ENUM('pending', 'funded', 'released', 'refunded', 'disputed', 'cancelled') DEFAULT 'pending',
        
        -- Timestamps
        funded_at TIMESTAMP NULL,
        released_at TIMESTAMP NULL,
        refunded_at TIMESTAMP NULL,
        
        -- Release conditions
        proof_approved TIMESTAMP NULL,
        min_posting_period_end TIMESTAMP NULL,
        auto_release_at TIMESTAMP NULL,
        
        -- Transaction references
        funding_transaction_id VARCHAR(100),
        release_transaction_id VARCHAR(100),
        
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        
        FOREIGN KEY (campaign_id) REFERENCES campaigns(id) ON DELETE CASCADE,
        FOREIGN KEY (influencer_campaign_id) REFERENCES influencer_campaigns(id) ON DELETE CASCADE,
        FOREIGN KEY (advertiser_id) REFERENCES users(id),
        FOREIGN KEY (influencer_id) REFERENCES users(id),
        INDEX idx_status (status),
        INDEX idx_campaign (campaign_id)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
    """,
    
    # Disputes Table
    """
    CREATE TABLE IF NOT EXISTS disputes (
        id INT AUTO_INCREMENT PRIMARY KEY,
        escrow_id INT NOT NULL,
        campaign_id INT NOT NULL,
        raised_by_id INT NOT NULL,
        against_id INT NOT NULL,
        
        -- Dispute details
        reason VARCHAR(100) NOT NULL,
        description TEXT NOT NULL,
        evidence_urls TEXT,
        
        -- Status
        status ENUM('open', 'investigating', 'resolved_advertiser', 'resolved_influencer', 'closed') DEFAULT 'open',
        
        -- Resolution
        assigned_admin_id INT,
        resolution_notes TEXT,
        resolution_amount DECIMAL(12,2),
        resolved_at TIMESTAMP NULL,
        
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        
        FOREIGN KEY (escrow_id) REFERENCES escrow_payments(id),
        FOREIGN KEY (campaign_id) REFERENCES campaigns(id),
        FOREIGN KEY (raised_by_id) REFERENCES users(id),
        FOREIGN KEY (against_id) REFERENCES users(id),
        FOREIGN KEY (assigned_admin_id) REFERENCES users(id),
        INDEX idx_status (status)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
    """,
    
    # Content Posting Requirements Table
    """
    CREATE TABLE IF NOT EXISTS content_posting_requirements (
        id INT AUTO_INCREMENT PRIMARY KEY,
        campaign_id INT NOT NULL,
        influencer_campaign_id INT NOT NULL,
        
        -- Requirements
        min_posting_days INT DEFAULT 7,
        must_include_tags TEXT,
        must_mention_brand VARCHAR(100),
        
        -- Verification
        last_verified_at TIMESTAMP NULL,
        verification_status ENUM('pending', 'verified', 'violation') DEFAULT 'pending',
        violation_reason TEXT,
        
        -- Timestamps
        posting_deadline TIMESTAMP NULL,
        content_must_stay_until TIMESTAMP NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        
        FOREIGN KEY (campaign_id) REFERENCES campaigns(id) ON DELETE CASCADE,
        FOREIGN KEY (influencer_campaign_id) REFERENCES influencer_campaigns(id) ON DELETE CASCADE,
        INDEX idx_status (verification_status)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
    """,
    
    # Fraud Alerts Table
    """
    CREATE TABLE IF NOT EXISTS fraud_alerts (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        alert_type VARCHAR(50) NOT NULL,
        severity ENUM('low', 'medium', 'high', 'critical') DEFAULT 'medium',
        description TEXT,
        details JSON,
        
        -- Status
        status ENUM('open', 'investigating', 'false_positive', 'confirmed', 'resolved') DEFAULT 'open',
        reviewed_by INT,
        reviewed_at TIMESTAMP NULL,
        action_taken TEXT,
        
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        
        FOREIGN KEY (user_id) REFERENCES users(id),
        FOREIGN KEY (reviewed_by) REFERENCES users(id),
        INDEX idx_user (user_id),
        INDEX idx_status (status),
        INDEX idx_severity (severity)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
    """,
    
    # Login Attempts Table (for rate limiting tracking)
    """
    CREATE TABLE IF NOT EXISTS login_attempts (
        id INT AUTO_INCREMENT PRIMARY KEY,
        email VARCHAR(255) NOT NULL,
        ip_address VARCHAR(45) NOT NULL,
        user_agent TEXT,
        success BOOLEAN DEFAULT FALSE,
        failure_reason VARCHAR(100),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        
        INDEX idx_email (email),
        INDEX idx_ip (ip_address),
        INDEX idx_created (created_at)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
    """
]

print("Creating risk mitigation tables...")

for i, sql in enumerate(tables, 1):
    try:
        conn.execute(text(sql))
        print(f"[{i}/{len(tables)}] Table created successfully")
    except Exception as e:
        error_msg = str(e)
        if "already exists" in error_msg.lower():
            print(f"[{i}/{len(tables)}] Table already exists")
        else:
            print(f"[{i}/{len(tables)}] Error: {error_msg[:80]}")

conn.commit()
print("\nAll risk mitigation tables created!")
