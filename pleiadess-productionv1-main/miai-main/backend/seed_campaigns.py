import sys
import os
import random
from datetime import date, timedelta
import json

sys.path.append(os.getcwd())

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings
from app.models.campaign import Campaign, CampaignStatus
from app.models.user import User

def seed_campaigns():
    engine = create_engine(settings.DATABASE_URL)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()

    try:
        # Find advertisers
        advertisers = db.query(User).filter(User.role == 'advertiser').all()
        if not advertisers:
            print("No advertisers found! Please seed users first.")
            return

        print(f"Found {len(advertisers)} advertisers.")

        categories = ["Fashion", "Tech", "Beauty", "Fitness", "Food", "Travel", "Gaming", "Education"]
        platforms = ["instagram", "youtube", "tiktok"]
        
        campaign_templates = [
            ("Summer Collection Launch", "Promote our new summer clothing line with reels and posts.", "Fashion"),
            ("Tech Review Series", "Review our latest noise-cancelling headphones.", "Tech"),
            ("Skin Glow Challenge", "7-day challenge using our serum.", "Beauty"),
            ("Healthy Eating", "Showcase recipes using our organic oats.", "Food"),
            ("Travel Vlog: Bali", "Sponsor for your next travel vlog.", "Travel"),
            ("Fitness Gear Promo", "Workout routine wearing our gym wear.", "Fitness"),
            ("Mobile Game Launch", "Gameplay video for our new RPG.", "Gaming"),
            ("Coding Bootcamp", "Share your journey learning Python with us.", "Education"),
            ("Sustainable Living", "Daily tips for eco-friendly lifestyle.", "Lifestyle"),
            ("Holiday Gift Guide", "Feature our products in your gift guide.", "Lifestyle"),
            ("Smart Home Setup", "Tour of your smart home integration.", "Tech"),
            ("Makeup Tutorial", "Get ready with me using our palette.", "Beauty"),
            ("Street Food Tour", "Visit our new food truck chain.", "Food"),
            ("Yoga for Beginners", "Live session using our yoga mat.", "Fitness"),
            ("Crypto App Review", "Explain features of our wallet.", "Finance")
        ]

        created_count = 0
        
        for i in range(15):
            advertiser = random.choice(advertisers)
            template = campaign_templates[i % len(campaign_templates)]
            
            # 80% chance of being ACTIVE (Schema uses 'active', not 'open'), 20% DRAFT/COMPLETED
            status_choice = random.choices(
                ['active', 'draft', 'completed'],
                weights=[0.8, 0.1, 0.1]
            )[0]

            campaign = Campaign(
                advertiser_id=advertiser.id,
                title=f"{template[0]} #{i+1}",
                description=template[1],
                category=template[2],
                budget=random.randint(5000, 50000),
                platform_fee=500.0,
                status=status_choice,
                start_date=date.today(),
                end_date=date.today() + timedelta(days=random.randint(7, 30)),
                target_platforms=random.sample(platforms, k=random.randint(1, 2)),
                target_audience={"age_range": "18-35", "location": "India"},
                required_deliverables=["1 Reel", "1 Story"],
                total_applications=random.randint(0, 10)
            )
            
            db.add(campaign)
            created_count += 1
            print(f"Created campaign: {campaign.title} ({campaign.status})")

        db.commit()
        print(f"Successfully seeded {created_count} campaigns!")

    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Error seeding campaigns: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_campaigns()
