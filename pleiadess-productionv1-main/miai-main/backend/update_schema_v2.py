
from sqlalchemy import text
from app.core.database import SessionLocal

def fix_schema():
    db = SessionLocal()
    try:
        print("Checking influencer_campaigns table...")
        # Get existing columns
        res = db.execute(text("DESCRIBE influencer_campaigns"))
        existing = [r[0] for r in res]
        print(f"Existing columns: {existing}")
        
        # Columns to add
        to_add = [
            ("application_message", "TEXT"),
            ("proposed_content", "TEXT"),
            ("agreed_price", "FLOAT"),
            ("accepted_at", "DATETIME(6)"),
            ("rejected_at", "DATETIME(6)"),
            ("rejection_reason", "TEXT"),
            ("content_upload_start", "DATETIME(6)"),
            ("content_upload_end", "DATETIME(6)"),
            ("payment_status", "VARCHAR(50) DEFAULT 'pending'"),
            ("payment_amount", "FLOAT"),
            ("payment_at", "DATETIME(6)"),
            ("payment_released_at", "DATETIME(6)"),
            ("completed_at", "DATETIME(6)")
        ]
        
        for col, type in to_add:
            if col not in existing:
                print(f"Adding column {col} to influencer_campaigns...")
                db.execute(text(f"ALTER TABLE influencer_campaigns ADD COLUMN {col} {type}"))
        
        print("\nChecking campaigns table...")
        res = db.execute(text("DESCRIBE campaigns"))
        existing = [r[0] for r in res]
        
        to_add_campaigns = [
            ("total_applications", "INT DEFAULT 0"),
            ("selected_influencers", "INT DEFAULT 0")
        ]
        
        for col, type in to_add_campaigns:
            if col not in existing:
                print(f"Adding column {col} to campaigns...")
                db.execute(text(f"ALTER TABLE campaigns ADD COLUMN {col} {type}"))
                
        db.commit()
        print("\n✅ Schema updated successfully!")
    except Exception as e:
        print(f"❌ Error updating schema: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    fix_schema()
