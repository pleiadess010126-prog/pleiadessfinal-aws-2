import pymysql
import sys
import getpass

# Database configuration
# If your MySQL root has a password, change it below or enter when prompted
DB_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': '',  # Change this if your MySQL has a password
    'database': 'pleidess_db',
    'charset': 'utf8mb4'
}

# SQL statements for missing tables
SQL_STATEMENTS = [
    """
    CREATE TABLE IF NOT EXISTS posting_proofs (
        id INT AUTO_INCREMENT PRIMARY KEY,
        influencer_campaign_id INT NOT NULL,
        
        -- Proof Details
        platform VARCHAR(50),
        post_url VARCHAR(500) NOT NULL,
        screenshot_url VARCHAR(500),
        
        -- Content
        caption TEXT,
        posted_at TIMESTAMP NULL,
        
        -- Verification
        status VARCHAR(50) DEFAULT 'pending',
        verified_at TIMESTAMP NULL,
        verified_by INT,
        rejection_reason TEXT,
        
        -- Performance Metrics
        views INT DEFAULT 0,
        likes INT DEFAULT 0,
        comments INT DEFAULT 0,
        shares INT DEFAULT 0,
        
        -- Timestamps
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        
        FOREIGN KEY (influencer_campaign_id) REFERENCES influencer_campaigns(id) ON DELETE CASCADE,
        FOREIGN KEY (verified_by) REFERENCES users(id) ON DELETE SET NULL,
        INDEX idx_status (status),
        INDEX idx_influencer_campaign (influencer_campaign_id)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
    """,
    
    """
    CREATE TABLE IF NOT EXISTS campaign_analytics (
        id INT AUTO_INCREMENT PRIMARY KEY,
        campaign_id INT NOT NULL UNIQUE,
        
        -- Reach & Engagement
        total_reach INT DEFAULT 0,
        total_impressions INT DEFAULT 0,
        total_engagement INT DEFAULT 0,
        
        -- Social Metrics
        total_likes INT DEFAULT 0,
        total_comments INT DEFAULT 0,
        total_shares INT DEFAULT 0,
        total_views INT DEFAULT 0,
        
        -- Calculated Metrics
        engagement_rate FLOAT DEFAULT 0.0,
        ctr FLOAT DEFAULT 0.0,
        roi FLOAT DEFAULT 0.0,
        
        -- Participant Stats
        total_applicants INT DEFAULT 0,
        accepted_influencers INT DEFAULT 0,
        completed_influencers INT DEFAULT 0,
        
        -- Timestamps
        last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        
        FOREIGN KEY (campaign_id) REFERENCES campaigns(id) ON DELETE CASCADE,
        INDEX idx_campaign (campaign_id)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
    """,
    
    """
    CREATE TABLE IF NOT EXISTS campaign_content (
        id INT AUTO_INCREMENT PRIMARY KEY,
        campaign_id INT NOT NULL,
        
        -- Content Details
        content_type VARCHAR(50),
        file_url VARCHAR(500),
        file_name VARCHAR(255),
        caption TEXT,
        hashtags TEXT,
        
        -- Metadata
        is_primary BOOLEAN DEFAULT FALSE,
        `order` INT DEFAULT 0,
        
        -- Timestamps
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        
        FOREIGN KEY (campaign_id) REFERENCES campaigns(id) ON DELETE CASCADE,
        INDEX idx_campaign (campaign_id),
        INDEX idx_primary (is_primary)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
    """
]

def create_tables():
    """Create missing tables in MySQL database"""
    print("=" * 70)
    print("🔧 CREATING MISSING DATABASE TABLES")
    print("=" * 70)
    
    try:
        # Connect to database
        print(f"\n📡 Connecting to MySQL database: {DB_CONFIG['database']}...")
        connection = pymysql.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        print("✅ Connected successfully!\n")
        
        # Create each table
        tables_created = 0
        for i, sql in enumerate(SQL_STATEMENTS, 1):
            table_name = sql.split("CREATE TABLE IF NOT EXISTS ")[1].split(" (")[0].strip()
            
            print(f"📋 [{i}/3] Creating table: {table_name}...")
            
            try:
                cursor.execute(sql)
                connection.commit()
                print(f"   ✅ Table '{table_name}' created successfully!")
                tables_created += 1
            except Exception as e:
                print(f"   ⚠️  Error creating '{table_name}': {str(e)}")
        
        # Close connection
        cursor.close()
        connection.close()
        
        print("\n" + "=" * 70)
        print(f"🎉 COMPLETE! Created {tables_created}/3 tables")
        print("=" * 70)
        
        if tables_created == 3:
            print("\n✅ All missing tables have been created!")
            print("\n📌 Next steps:")
            print("   1. Restart the backend server")
            print("   2. Test the proof approval feature")
            print("   3. Check http://localhost:5173")
            return True
        else:
            print(f"\n⚠️  Only {tables_created}/3 tables were created")
            print("   Check the errors above for details")
            return False
            
    except pymysql.err.OperationalError as e:
        print(f"\n❌ Connection Error: {str(e)}")
        print("\n💡 Troubleshooting:")
        print("   • Make sure MySQL is running")
        print("   • Check database name: pleidess_db")
        print("   • Verify credentials in DB_CONFIG")
        return False
        
    except Exception as e:
        print(f"\n❌ Unexpected Error: {str(e)}")
        return False

if __name__ == "__main__":
    success = create_tables()
    sys.exit(0 if success else 1)
