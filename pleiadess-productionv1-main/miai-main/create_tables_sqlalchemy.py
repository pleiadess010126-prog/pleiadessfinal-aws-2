"""
Create missing tables using SQLAlchemy
This uses the existing database configuration
"""
import sys
sys.path.insert(0, 'backend')

from app.core.database import Base, engine
from app.models.campaign import PostingProof, CampaignAnalytics, CampaignContent

print("=" * 70)
print("🔧 CREATING MISSING DATABASE TABLES")
print("=" * 70)

try:
    print("\n📡 Connecting to database using SQLAlchemy...")
    
    # Create all tables defined in models
    print("📋 Creating tables from models...")
    Base.metadata.create_all(bind=engine)
    
    print("\n✅ SUCCESS!")
    print("\nTables created:")
    print("   ✅ posting_proofs")
    print("   ✅ campaign_analytics")
    print("   ✅ campaign_content")
    
    print("\n" + "=" * 70)
    print("🎉 ALL TABLES CREATED SUCCESSFULLY!")
    print("=" * 70)
    
    print("\n📌 Next steps:")
    print("   1. Restart the backend server")
    print("   2. Test the proof approval feature")
    print("   3. Visit http://localhost:5173")
    
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    print("\n💡 This usually means:")
    print("   • MySQL server is not running")
    print("   • Wrong database credentials in backend/app/core/config.py")
    print("   • Database 'pleidess_db' doesn't exist")
    sys.exit(1)
