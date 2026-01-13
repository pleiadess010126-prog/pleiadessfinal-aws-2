import sys
import os
sys.path.append(os.getcwd())
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app.core.config import settings
from app.models.campaign import Campaign
from app.models.user import User

def check():
    engine = create_engine(settings.DATABASE_URL)
    SessionLocal = sessionmaker(bind=engine)
    db = SessionLocal()

    try:
        print(f"Connected to Database: {engine.url.database}")
        campaigns = db.query(Campaign).all()
        print(f"Total Campaigns in DB: {len(campaigns)}")
        
        active = db.query(Campaign).filter(Campaign.status == 'active').count()
        open_status = db.query(Campaign).filter(Campaign.status == 'open').count()
        draft = db.query(Campaign).filter(Campaign.status == 'draft').count()
        
        print(f"Status Counts: Active={active}, Open={open_status}, Draft={draft}")
        
        if campaigns:
            c = campaigns[0]
            print(f"Sample: ID={c.id}, Title='{c.title}', Status='{c.status}'")
            
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Error reading DB: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    check()
