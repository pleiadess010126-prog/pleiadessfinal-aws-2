"""
Diagnostic script to find the exact 500 error
"""
import sys
sys.path.insert(0, 'backend')

from sqlalchemy import inspect
from app.core.database import engine
from app.models.user import User, InfluencerProfile, AdvertiserProfile
from app.models.campaign import Campaign, InfluencerCampaign, PostingProof, CampaignAnalytics

print("=" * 70)
print("🔍 DIAGNOSING DATABASE SCHEMA")
print("=" * 70)

# Get database inspector
inspector = inspect(engine)

# Check each model's table
models_to_check = [
    ('users', User),
    ('influencer_profiles', InfluencerProfile),
    ('advertiser_profiles', AdvertiserProfile),
    ('campaigns', Campaign),
    ('influencer_campaigns', InfluencerCampaign),
    ('posting_proofs', PostingProof),
    ('campaign_analytics', CampaignAnalytics),
]

print("\n📋 Checking tables and columns...\n")

issues_found = []

for table_name, model in models_to_check:
    print(f"Checking: {table_name}")
    
    # Check if table exists
    if table_name not in inspector.get_table_names():
        print(f"   ❌ TABLE MISSING: {table_name}")
        issues_found.append(f"Missing table: {table_name}")
        continue
    
    # Get columns from database
    db_columns = {col['name'] for col in inspector.get_columns(table_name)}
    
    # Get columns from model
    model_columns = {col.name for col in model.__table__.columns}
    
    # Find mismatches
    missing_in_db = model_columns - db_columns
    extra_in_db = db_columns - model_columns
    
    if missing_in_db:
        print(f"   ⚠️  Missing columns in database: {missing_in_db}")
        issues_found.append(f"{table_name}: missing columns {missing_in_db}")
    
    if extra_in_db:
        print(f"   ℹ️  Extra columns in database: {extra_in_db}")
    
    if not missing_in_db and not extra_in_db:
        print(f"   ✅ OK - {len(db_columns)} columns match")

print("\n" + "=" * 70)

if issues_found:
    print("⚠️  ISSUES FOUND:")
    print("=" * 70)
    for issue in issues_found:
        print(f"   • {issue}")
    
    print("\n💡 These mismatches are causing the 500 errors!")
    
else:
    print("✅ NO SCHEMA MISMATCHES FOUND")
    print("=" * 70)
    print("\nThe 500 error might be caused by:")
    print("   • Missing data in a required field")
    print("   • Foreign key constraint violation")
    print("   • Business logic error in the code")

print()
