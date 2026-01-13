import app.models.campaign
import app.models.user
from app.core.database import SessionLocal
from app.models.campaign import Campaign, CampaignStatus
from app.models.user import User

def create_test_campaign():
    db = SessionLocal()
    # Find the advertiser user
    advertiser = db.query(User).filter(User.email == "brand@antigravity.com").first()
    if not advertiser:
        # Try advertiser@test.com
        advertiser = db.query(User).filter(User.email == "advertiser@test.com").first()
    
    if not advertiser:
        print("No advertiser found to own the campaign.")
        return

    campaign = Campaign(
        advertiser_id=advertiser.id,
        title="Test campaign 1",
        description="Need to create a campaign...",
        budget=5000.0,
        max_influencers=1,
        status="open", # Use string "open" instead of Enum
        is_public=True
    )
    db.add(campaign)
    db.commit()
    db.refresh(campaign)
    print(f"Created campaign: {campaign.title} (ID: {campaign.id}, Owner: {advertiser.email})")
    db.close()

if __name__ == "__main__":
    create_test_campaign()
