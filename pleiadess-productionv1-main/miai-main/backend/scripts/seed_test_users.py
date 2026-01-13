"""
Seed script to create test users for the Pleiadess application.
Creates an advertiser, influencer, and admin user for testing purposes.
"""

import sys
import os

# Add the parent directory to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from passlib.context import CryptContext
from datetime import datetime
import json

# Import models
from app.models.user import User, InfluencerProfile, UserRole
from app.core.database import Base

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Database connection
DATABASE_URL = "sqlite:///./pleidess.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def create_test_users():
    """Create test users for testing the application."""
    db = SessionLocal()
    
    try:
        # Test user credentials
        test_users = [
            {
                "email": "advertiser@test.com",
                "password": "Test123!",
                "full_name": "Test Advertiser",
                "phone": "9876543210",
                "role": UserRole.ADVERTISER,
                "is_active": True,
                "is_verified": True,
            },
            {
                "email": "influencer@test.com", 
                "password": "Test123!",
                "full_name": "Test Influencer",
                "phone": "9876543211",
                "role": UserRole.INFLUENCER,
                "is_active": True,
                "is_verified": True,
            },
            {
                "email": "admin@test.com",
                "password": "Admin123!",
                "full_name": "Test Admin",
                "phone": "9876543212",
                "role": UserRole.ADMIN,
                "is_active": True,
                "is_verified": True,
            },
        ]
        
        created_users = []
        
        for user_data in test_users:
            # Check if user already exists
            existing_user = db.query(User).filter(User.email == user_data["email"]).first()
            
            if existing_user:
                print(f"  ⚠️  User '{user_data['email']}' already exists (ID: {existing_user.id})")
                created_users.append(existing_user)
                continue
            
            # Create new user
            new_user = User(
                email=user_data["email"],
                hashed_password=hash_password(user_data["password"]),
                full_name=user_data["full_name"],
                phone=user_data["phone"],
                role=user_data["role"],
                is_active=user_data["is_active"],
                is_verified=user_data["is_verified"],
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow(),
            )
            
            db.add(new_user)
            db.flush()  # Get the user ID
            
            # If influencer, create an influencer profile
            if user_data["role"] == UserRole.INFLUENCER:
                influencer_profile = InfluencerProfile(
                    user_id=new_user.id,
                    bio="Test influencer with expertise in tech and lifestyle content. I love creating engaging content for brands!",
                    specialization="Tech & Lifestyle",
                    niches=["Technology", "Lifestyle", "Gadgets", "Reviews"],
                    city="Chennai",
                    state="Tamil Nadu",
                    country="India",
                    instagram_handle="@testinfluencer",
                    instagram_followers=50000,
                    instagram_engagement_rate=4.5,
                    instagram_verified=True,
                    youtube_handle="TestInfluencer",
                    youtube_subscribers=25000,
                    youtube_engagement_rate=3.8,
                    youtube_verified=False,
                    tiktok_handle="@testinfluencer",
                    tiktok_followers=75000,
                    tiktok_engagement_rate=6.2,
                    tiktok_verified=False,
                    # Audience demographics - using individual columns
                    audience_gender_male=45.0,
                    audience_gender_female=55.0,
                    audience_age_18_24=35.0,
                    audience_age_25_34=40.0,
                    audience_age_35_plus=25.0,
                    # Pricing
                    price_per_post_instagram=5000.0,
                    price_per_video_youtube=15000.0,
                    price_per_video_tiktok=3000.0,
                    average_rating=4.5,
                    total_campaigns_completed=12,
                    has_verification_badge=True,
                )
                db.add(influencer_profile)
            
            db.commit()
            created_users.append(new_user)
            print(f"  ✅ Created user '{user_data['email']}' (ID: {new_user.id}, Role: {user_data['role'].value})")
        
        print("\n" + "="*60)
        print("🎉 TEST USER CREDENTIALS")
        print("="*60)
        print("\n📱 ADVERTISER (Brand):")
        print("   Email: advertiser@test.com")
        print("   Password: Test123!")
        print("\n🎭 INFLUENCER:")
        print("   Email: influencer@test.com")
        print("   Password: Test123!")
        print("\n👑 ADMIN:")
        print("   Email: admin@test.com")
        print("   Password: Admin123!")
        print("\n" + "="*60)
        
        return True
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error creating test users: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        db.close()

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🌱 PLEIDESS - SEED TEST USERS")
    print("="*60 + "\n")
    
    success = create_test_users()
    
    if success:
        print("\n✅ Seeding completed successfully!")
    else:
        print("\n❌ Seeding failed!")
        sys.exit(1)
