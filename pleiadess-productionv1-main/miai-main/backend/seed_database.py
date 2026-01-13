"""
Comprehensive Database Seeding Script
Creates realistic test data for Pleiadess platform
"""
from datetime import datetime, timedelta
from app.core.database import SessionLocal, Base, engine
from app.models.user import User, UserRole, InfluencerProfile, AdviserProfile
from app.models.campaign import Campaign, InfluencerCampaign, CampaignAnalytics
from app.core.security import get_password_hash
from sqlalchemy.orm import Session
import json

def seed_database():
    """Main seeding function"""
    db = SessionLocal()
    
    try:
        print("\n🌱 Starting database seeding...\n")
        
        # Clear existing data (optional - comment out if you want to keep existing data)
        clear_existing_data(db)
        
        # Seed users
        users = seed_users(db)
        
        # Seed campaigns
        campaigns = seed_campaigns(db, users)
        
        # Seed influencer-campaign relationships
        seed_influencer_campaigns(db, users, campaigns)
        
        # Seed campaign analytics
        seed_analytics(db, campaigns)
        
        db.commit()
        print_summary(users, campaigns)
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error during seeding: {e}")
        raise
    finally:
        db.close()


def clear_existing_data(db: Session):
    """Clear existing data for fresh seeding"""
    print("🗑️  Clearing existing data...")
    db.query(CampaignAnalytics).delete()
    db.query(InfluencerCampaign).delete()
    db.query(Campaign).delete()
    db.query(InfluencerProfile).delete()
    db.query(AdviserProfile).delete()
    db.query(User).delete()
    db.commit()
    print("   ✓ Data cleared\n")


def seed_users(db: Session) -> dict:
    """Create test users with profiles"""
    print("👤 Creating users...")
    
    users = {}
    
    # === INFLUENCERS ===
    influencers_data = [
        {
            "email": "priya.sharma@email.com",
            "password": "Influencer123!",
            "full_name": "Priya Sharma",
            "phone": "+91-9876543210",
            "profile": {
                "bio": "Fashion & Lifestyle blogger with 5+ years of experience. Love creating content about sustainable fashion and travel.",
                "specialization": "Fashion",
                "niches": ["Fashion", "Lifestyle", "Travel", "Sustainability"],
                "city": "Mumbai",
                "state": "Maharashtra",
                "instagram_handle": "@priyastyles",
                "instagram_followers": 150000,
                "instagram_engagement_rate": 4.5,
                "youtube_handle": "PriyaStyleVlog",
                "youtube_subscribers": 75000,
                "price_per_post_instagram": 15000,
                "price_per_video_youtube": 50000,
                "average_rating": 4.8,
                "total_campaigns_completed": 25,
                "total_earnings": 350000
            }
        },
        {
            "email": "rahul.tech@email.com",
            "password": "Influencer123!",
            "full_name": "Rahul Kumar",
            "phone": "+91-9876543211",
            "profile": {
                "bio": "Tech enthusiast & gadget reviewer. Breaking down complex tech for everyday users.",
                "specialization": "Technology",
                "niches": ["Technology", "Gadgets", "AI", "Software"],
                "city": "Bangalore",
                "state": "Karnataka",
                "instagram_handle": "@rahul_tech",
                "instagram_followers": 200000,
                "instagram_engagement_rate": 5.2,
                "youtube_handle": "RahulTechReviews",
                "youtube_subscribers": 500000,
                "price_per_post_instagram": 25000,
                "price_per_video_youtube": 100000,
                "average_rating": 4.9,
                "total_campaigns_completed": 40,
                "total_earnings": 850000
            }
        },
        {
            "email": "ananya.fitness@email.com",
            "password": "Influencer123!",
            "full_name": "Ananya Reddy",
            "phone": "+91-9876543212",
            "profile": {
                "bio": "Certified fitness trainer & nutritionist. Helping people achieve their health goals.",
                "specialization": "Fitness",
                "niches": ["Fitness", "Health", "Nutrition", "Wellness"],
                "city": "Hyderabad",
                "state": "Telangana",
                "instagram_handle": "@ananyafitness",
                "instagram_followers": 300000,
                "instagram_engagement_rate": 6.1,
                "youtube_handle": "AnanyaFit",
                "youtube_subscribers": 250000,
                "price_per_post_instagram": 35000,
                "price_per_video_youtube": 75000,
                "average_rating": 4.7,
                "total_campaigns_completed": 35,
                "total_earnings": 600000
            }
        },
        {
            "email": "vikram.food@email.com",
            "password": "Influencer123!",
            "full_name": "Vikram Patel",
            "phone": "+91-9876543213",
            "profile": {
                "bio": "Food blogger & chef. Exploring cuisines from around the world.",
                "specialization": "Food",
                "niches": ["Food", "Cooking", "Restaurants", "Recipes"],
                "city": "Delhi",
                "state": "Delhi",
                "instagram_handle": "@vikrameats",
                "instagram_followers": 180000,
                "instagram_engagement_rate": 5.8,
                "youtube_handle": "VikramKitchen",
                "youtube_subscribers": 120000,
                "price_per_post_instagram": 20000,
                "price_per_video_youtube": 60000,
                "average_rating": 4.6,
                "total_campaigns_completed": 20,
                "total_earnings": 280000
            }
        },
        {
            "email": "neha.beauty@email.com",
            "password": "Influencer123!",
            "full_name": "Neha Gupta",
            "phone": "+91-9876543214",
            "profile": {
                "bio": "Beauty & skincare expert. Sharing honest reviews and makeup tutorials.",
                "specialization": "Beauty",
                "niches": ["Beauty", "Skincare", "Makeup", "Haircare"],
                "city": "Pune",
                "state": "Maharashtra",
                "instagram_handle": "@nehabeauty",
                "instagram_followers": 250000,
                "instagram_engagement_rate": 7.2,
                "youtube_handle": "NehaGlowUp",
                "youtube_subscribers": 180000,
                "price_per_post_instagram": 30000,
                "price_per_video_youtube": 80000,
                "average_rating": 4.9,
                "total_campaigns_completed": 45,
                "total_earnings": 720000
            }
        }
    ]
    
    for idx, inf_data in enumerate(influencers_data, 1):
        user = User(
            email=inf_data["email"],
            hashed_password=get_password_hash(inf_data["password"]),
            full_name=inf_data["full_name"],
            phone=inf_data["phone"],
            role=UserRole.INFLUENCER.value,
            is_active=True,
            is_verified=True,
            verification_status="verified"
        )
        db.add(user)
        db.flush()
        
        profile = InfluencerProfile(
            user_id=user.id,
            **inf_data["profile"]
        )
        db.add(profile)
        users[f"influencer_{idx}"] = user
        print(f"   ✓ Influencer: {inf_data['full_name']}")
    
    # === ADVERTISERS/BRANDS ===
    advertisers_data = [
        {
            "email": "marketing@techcorp.com",
            "password": "Brand123!",
            "full_name": "TechCorp Marketing",
            "phone": "+91-9876543220",
            "profile": {
                "company_name": "TechCorp Solutions",
                "industry": "Technology",
                "website": "https://techcorp.in",
                "company_size": "500-1000",
                "average_rating": 4.7,
                "total_campaigns": 15,
                "total_spent": 2500000
            }
        },
        {
            "email": "brand@fashionista.com",
            "password": "Brand123!",
            "full_name": "Fashionista Brand Manager",
            "phone": "+91-9876543221",
            "profile": {
                "company_name": "Fashionista India",
                "industry": "Fashion & Apparel",
                "website": "https://fashionista.in",
                "company_size": "100-500",
                "average_rating": 4.5,
                "total_campaigns": 20,
                "total_spent": 1800000
            }
        },
        {
            "email": "marketing@healthplus.com",
            "password": "Brand123!",
            "full_name": "HealthPlus Marketing",
            "phone": "+91-9876543222",
            "profile": {
                "company_name": "HealthPlus Supplements",
                "industry": "Health & Wellness",
                "website": "https://healthplus.in",
                "company_size": "50-100",
                "average_rating": 4.8,
                "total_campaigns": 12,
                "total_spent": 1200000
            }
        },
        {
            "email": "social@foodiebrand.com",
            "password": "Brand123!",
            "full_name": "Foodie Brand Manager",
            "phone": "+91-9876543223",
            "profile": {
                "company_name": "Foodie Delights",
                "industry": "Food & Beverage",
                "website": "https://foodiedelights.in",
                "company_size": "100-500",
                "average_rating": 4.6,
                "total_campaigns": 18,
                "total_spent": 950000
            }
        }
    ]
    
    for idx, adv_data in enumerate(advertisers_data, 1):
        user = User(
            email=adv_data["email"],
            hashed_password=get_password_hash(adv_data["password"]),
            full_name=adv_data["full_name"],
            phone=adv_data["phone"],
            role=UserRole.ADVERTISER.value,
            is_active=True,
            is_verified=True,
            verification_status="verified"
        )
        db.add(user)
        db.flush()
        
        profile = AdviserProfile(
            user_id=user.id,
            **adv_data["profile"]
        )
        db.add(profile)
        users[f"advertiser_{idx}"] = user
        print(f"   ✓ Brand: {adv_data['profile']['company_name']}")
    
    # === ADMIN ===
    admin = User(
        email="admin@pleidess.com",
        hashed_password=get_password_hash("AdminPass123!"),
        full_name="Pleiadess Admin",
        phone="+91-9876543200",
        role=UserRole.ADMIN.value,
        is_active=True,
        is_verified=True,
        verification_status="verified"
    )
    db.add(admin)
    users["admin"] = admin
    print(f"   ✓ Admin: Pleiadess Admin")
    
    db.flush()
    print(f"   → Created {len(users)} users\n")
    return users


def seed_campaigns(db: Session, users: dict) -> list:
    """Create sample campaigns"""
    print("📢 Creating campaigns...")
    
    campaigns = []
    today = datetime.now().date()
    
    campaigns_data = [
        {
            "advertiser_key": "advertiser_1",
            "title": "TechCorp AI Assistant Launch",
            "description": "We're launching our revolutionary AI assistant and looking for tech influencers to showcase its features. Create engaging content demonstrating how AI can simplify daily tasks.",
            "category": "Technology",
            "budget": 500000,
            "status": "active",
            "required_deliverables": ["1 YouTube Video (5-10 min)", "2 Instagram Reels", "3 Instagram Stories"],
            "target_platforms": ["YouTube", "Instagram"],
            "target_audience": {"age": "18-35", "interests": ["Technology", "AI", "Productivity"]},
            "start_date": today,
            "end_date": today + timedelta(days=30)
        },
        {
            "advertiser_key": "advertiser_2",
            "title": "Summer Fashion Collection 2025",
            "description": "Launch campaign for our new summer collection. We need fashion influencers to create stunning visuals and outfit inspiration content.",
            "category": "Fashion",
            "budget": 300000,
            "status": "active",
            "required_deliverables": ["3 Instagram Posts", "5 Instagram Stories", "1 Reel"],
            "target_platforms": ["Instagram"],
            "target_audience": {"age": "18-34", "gender": "Female", "interests": ["Fashion", "Lifestyle"]},
            "start_date": today - timedelta(days=5),
            "end_date": today + timedelta(days=25)
        },
        {
            "advertiser_key": "advertiser_3",
            "title": "HealthPlus Protein Launch",
            "description": "Introducing our new plant-based protein powder. Looking for fitness influencers to share their workout routines and demonstrate product benefits.",
            "category": "Fitness",
            "budget": 200000,
            "status": "active",
            "required_deliverables": ["2 YouTube Videos", "3 Instagram Posts", "Workout Tutorial"],
            "target_platforms": ["YouTube", "Instagram"],
            "target_audience": {"age": "20-40", "interests": ["Fitness", "Health", "Nutrition"]},
            "start_date": today,
            "end_date": today + timedelta(days=45)
        },
        {
            "advertiser_key": "advertiser_4",
            "title": "Foodie Delights Restaurant Review",
            "description": "We're opening 5 new locations across India! We need food influencers to visit and create authentic review content.",
            "category": "Food",
            "budget": 150000,
            "status": "active",
            "required_deliverables": ["1 YouTube Video", "2 Instagram Reels", "Google Review"],
            "target_platforms": ["YouTube", "Instagram"],
            "target_audience": {"age": "18-45", "interests": ["Food", "Restaurants", "Travel"]},
            "start_date": today - timedelta(days=10),
            "end_date": today + timedelta(days=20)
        },
        {
            "advertiser_key": "advertiser_1",
            "title": "Smart Home Device Integration",
            "description": "Showcase our smart home ecosystem with integration tutorials. Looking for tech-savvy creators.",
            "category": "Technology",
            "budget": 400000,
            "status": "draft",
            "required_deliverables": ["2 YouTube Videos", "Setup Tutorial", "3 Instagram Posts"],
            "target_platforms": ["YouTube", "Instagram"],
            "target_audience": {"age": "25-45", "interests": ["Smart Home", "IoT", "Technology"]},
            "start_date": today + timedelta(days=15),
            "end_date": today + timedelta(days=60)
        },
        {
            "advertiser_key": "advertiser_2",
            "title": "Winter Collection Preview",
            "description": "Early access campaign for our upcoming winter collection. Exclusive influencer preview.",
            "category": "Fashion",
            "budget": 250000,
            "status": "completed",
            "required_deliverables": ["2 Instagram Posts", "1 Reel", "Unboxing Story"],
            "target_platforms": ["Instagram"],
            "target_audience": {"age": "18-40", "interests": ["Fashion", "Premium Brands"]},
            "start_date": today - timedelta(days=60),
            "end_date": today - timedelta(days=30)
        },
        {
            "advertiser_key": "advertiser_3",
            "title": "Yoga & Wellness Retreat Promo",
            "description": "Promote our wellness retreat packages. Looking for yoga and wellness influencers.",
            "category": "Wellness",
            "budget": 180000,
            "status": "in_progress",
            "required_deliverables": ["1 YouTube Vlog", "Daily Instagram Stories", "2 Posts"],
            "target_platforms": ["YouTube", "Instagram"],
            "target_audience": {"age": "25-50", "interests": ["Yoga", "Wellness", "Travel"]},
            "start_date": today - timedelta(days=7),
            "end_date": today + timedelta(days=14)
        },
        {
            "advertiser_key": "advertiser_4",
            "title": "Home Cooking Series Sponsorship",
            "description": "Sponsor a home cooking series featuring our kitchen products and ingredients.",
            "category": "Food",
            "budget": 350000,
            "status": "active",
            "required_deliverables": ["4 Recipe Videos", "Instagram Carousel Posts", "Story Highlights"],
            "target_platforms": ["YouTube", "Instagram"],
            "target_audience": {"age": "25-55", "interests": ["Cooking", "Home Chef", "Recipes"]},
            "start_date": today,
            "end_date": today + timedelta(days=60)
        }
    ]
    
    for camp_data in campaigns_data:
        advertiser = users[camp_data.pop("advertiser_key")]
        
        campaign = Campaign(
            advertiser_id=advertiser.id,
            title=camp_data["title"],
            description=camp_data["description"],
            category=camp_data["category"],
            budget=camp_data["budget"],
            status=camp_data["status"],
            required_deliverables=camp_data["required_deliverables"],
            target_platforms=camp_data["target_platforms"],
            target_audience=camp_data["target_audience"],
            start_date=camp_data["start_date"],
            end_date=camp_data["end_date"],
            platform_fee=camp_data["budget"] * 0.15  # 15% platform fee
        )
        db.add(campaign)
        campaigns.append(campaign)
        print(f"   ✓ Campaign: {camp_data['title'][:40]}...")
    
    db.flush()
    print(f"   → Created {len(campaigns)} campaigns\n")
    return campaigns


def seed_influencer_campaigns(db: Session, users: dict, campaigns: list):
    """Create influencer-campaign relationships (applications, assignments)"""
    print("🤝 Creating campaign relationships...")
    
    relationships = [
        # Active campaign applications
        {"campaign_idx": 0, "influencer_key": "influencer_2", "status": "accepted", "agreed_price": 100000},
        {"campaign_idx": 0, "influencer_key": "influencer_1", "status": "applied", "agreed_price": None},
        
        {"campaign_idx": 1, "influencer_key": "influencer_1", "status": "accepted", "agreed_price": 35000},
        {"campaign_idx": 1, "influencer_key": "influencer_5", "status": "accepted", "agreed_price": 40000},
        
        {"campaign_idx": 2, "influencer_key": "influencer_3", "status": "active", "agreed_price": 75000},
        {"campaign_idx": 2, "influencer_key": "influencer_1", "status": "applied", "agreed_price": None},
        
        {"campaign_idx": 3, "influencer_key": "influencer_4", "status": "submitted", "agreed_price": 60000},
        
        {"campaign_idx": 5, "influencer_key": "influencer_1", "status": "completed", "agreed_price": 45000},
        {"campaign_idx": 5, "influencer_key": "influencer_5", "status": "completed", "agreed_price": 50000},
        
        {"campaign_idx": 6, "influencer_key": "influencer_3", "status": "active", "agreed_price": 60000},
        
        {"campaign_idx": 7, "influencer_key": "influencer_4", "status": "accepted", "agreed_price": 80000},
    ]
    
    count = 0
    for rel in relationships:
        influencer = users[rel["influencer_key"]]
        campaign = campaigns[rel["campaign_idx"]]
        
        inf_campaign = InfluencerCampaign(
            campaign_id=campaign.id,
            influencer_id=influencer.id,
            status=rel["status"],
            agreed_price=rel["agreed_price"],
            application_message=f"I would love to work on this {campaign.category} campaign. My experience in this niche makes me a perfect fit!",
            proposed_content="I plan to create engaging content that resonates with my audience while highlighting the key features of your product/service."
        )
        
        if rel["status"] in ["accepted", "active", "submitted", "completed"]:
            inf_campaign.accepted_at = datetime.now() - timedelta(days=5)
            inf_campaign.payment_status = "paid" if rel["status"] == "completed" else "pending"
            inf_campaign.payment_amount = rel["agreed_price"]
        
        if rel["status"] == "completed":
            inf_campaign.completed_at = datetime.now() - timedelta(days=2)
            inf_campaign.payment_released_at = datetime.now() - timedelta(days=1)
        
        db.add(inf_campaign)
        count += 1
    
    print(f"   → Created {count} campaign relationships\n")


def seed_analytics(db: Session, campaigns: list):
    """Create campaign analytics"""
    print("📊 Creating analytics...")
    
    import random
    
    for campaign in campaigns:
        analytics = CampaignAnalytics(
            campaign_id=campaign.id,
            total_reach=random.randint(50000, 500000),
            total_impressions=random.randint(100000, 1000000),
            total_engagement=random.randint(5000, 50000),
            total_likes=random.randint(3000, 30000),
            total_comments=random.randint(100, 2000),
            total_shares=random.randint(50, 500),
            total_views=random.randint(10000, 200000),
            engagement_rate=round(random.uniform(2.0, 8.0), 2),
            ctr=round(random.uniform(0.5, 5.0), 2),
            roi=round(random.uniform(1.5, 5.0), 2),
            total_applicants=random.randint(5, 25),
            accepted_influencers=random.randint(1, 5),
            completed_influencers=random.randint(0, 3)
        )
        db.add(analytics)
    
    print(f"   → Created analytics for {len(campaigns)} campaigns\n")


def print_summary(users: dict, campaigns: list):
    """Print summary of seeded data"""
    print("\n" + "="*60)
    print("✅ DATABASE SEEDING COMPLETED SUCCESSFULLY!")
    print("="*60)
    
    print("\n📋 TEST CREDENTIALS:")
    print("-"*60)
    print("INFLUENCERS (all password: Influencer123!)")
    print("  • priya.sharma@email.com    - Fashion/Lifestyle")
    print("  • rahul.tech@email.com      - Technology")
    print("  • ananya.fitness@email.com  - Fitness")
    print("  • vikram.food@email.com     - Food")
    print("  • neha.beauty@email.com     - Beauty")
    print()
    print("BRANDS (all password: Brand123!)")
    print("  • marketing@techcorp.com    - TechCorp Solutions")
    print("  • brand@fashionista.com     - Fashionista India")
    print("  • marketing@healthplus.com  - HealthPlus Supplements")
    print("  • social@foodiebrand.com    - Foodie Delights")
    print()
    print("ADMIN")
    print("  • admin@pleidess.com        - Password: AdminPass123!")
    print("-"*60)
    
    print(f"\n📊 SUMMARY:")
    print(f"  • {sum(1 for k in users if 'influencer' in k)} Influencers")
    print(f"  • {sum(1 for k in users if 'advertiser' in k)} Brands/Advertisers")
    print(f"  • 1 Admin")
    print(f"  • {len(campaigns)} Campaigns")
    print("="*60 + "\n")


if __name__ == "__main__":
    seed_database()
