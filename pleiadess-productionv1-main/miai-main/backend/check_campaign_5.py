import app.models.campaign
import app.models.user
from app.core.database import SessionLocal
from app.models.campaign import Campaign

db = SessionLocal()
c = db.query(Campaign).filter(Campaign.id == 5).first()
if c:
    print(f"ID: {c.id}")
    print(f"Title: {c.title}")
    print(f"Budget: {c.budget}")
    print(f"Max Influencers: {c.max_influencers}")
    print(f"Price per Influencer: {c.price_per_influencer}")
    print(f"Advertiser ID: {c.advertiser_id}")
else:
    print("Campaign 5 not found")
db.close()
