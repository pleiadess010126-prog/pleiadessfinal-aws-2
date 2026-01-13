import sys
import os
sys.path.append(os.getcwd())

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings
from app.models.user import User
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def fix_passwords():
    engine = create_engine(settings.DATABASE_URL)
    SessionLocal = sessionmaker(bind=engine)
    db = SessionLocal()
    
    try:
        # Hash for Test123!
        correct_hash = pwd_context.hash("Test123!")
        print(f"New hash: {correct_hash[:30]}...")
        
        # Update all influencers
        influencers = db.query(User).filter(User.role == 'influencer').all()
        print(f"Found {len(influencers)} influencers")
        
        for u in influencers:
            u.hashed_password = correct_hash
        
        db.commit()
        print("Updated all influencer passwords to Test123!")
        
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    fix_passwords()
