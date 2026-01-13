"""
Database seeding script
Creates default test users
"""
from app.core.database import SessionLocal
from app.models.user import User, UserRole, InfluencerProfile, AdviserProfile
from app.core.security import get_password_hash
from sqlalchemy.orm import Session

def seed_users(db: Session):
    # Check if users already exist
    existing_user = db.query(User).filter(User.email == "test@antigravity.com").first()
    if existing_user:
        print("Test users already exist!")
        return

    print("Seeding default users...")

    # 1. Test Influencer
    influencer = User(
        email="test@antigravity.com",
        hashed_password=get_password_hash("Password123!"),
        full_name="Test Influencer",
        role=UserRole.INFLUENCER,
        is_active=True,
        is_verified=True
    )
    db.add(influencer)
    db.flush()  # To get the ID

    influencer_profile = InfluencerProfile(
        user_id=influencer.id,
        bio="I am a professional influencer testing the Antigravity platform.",
        specialization="Technology",
        niches=["AI", "SaaS", "Gadgets"]
    )
    db.add(influencer_profile)

    # 2. Test Advertiser
    advertiser = User(
        email="brand@antigravity.com",
        hashed_password=get_password_hash("BrandPassword123!"),
        full_name="Test Brand Manager",
        role=UserRole.ADVERTISER,
        is_active=True,
        is_verified=True
    )
    db.add(advertiser)
    db.flush()

    advertiser_profile = AdviserProfile(
        user_id=advertiser.id,
        company_name="Antigravity Dynamics",
        industry="Technology",
        website="https://antigravity.com"
    )
    db.add(advertiser_profile)

    # 3. Admin User
    admin = User(
        email="admin@antigravity.com",
        hashed_password=get_password_hash("AdminPassword123!"),
        full_name="Antigravity Admin",
        role=UserRole.ADMIN,
        is_active=True,
        is_verified=True
    )
    db.add(admin)

    db.commit()
    print("✅ Successfully seeded 3 default users!")
    print("\n--- TEST CREDENTIALS ---")
    print("Influencer: test@antigravity.com / Password123!")
    print("Advertiser: brand@antigravity.com / BrandPassword123!")
    print("Admin:      admin@antigravity.com / AdminPassword123!")
    print("------------------------")

if __name__ == "__main__":
    db = SessionLocal()
    try:
        seed_users(db)
    finally:
        db.close()
