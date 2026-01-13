from app.core.database import engine
from sqlalchemy import text

def update_enum():
    with engine.connect() as conn:
        try:
            # Check if 'invited' already exists to avoid error
            # We can just try to add it and ignore the error if it exists, 
            # but Postgres doesn't support IF NOT EXISTS for ADD VALUE directly in some versions
            conn.execute(text("ALTER TYPE influencercampaignstatus ADD VALUE 'invited'"))
            conn.commit()
            print("Successfully added 'invited' to InfluencerCampaignStatus")
        except Exception as e:
            if "already exists" in str(e):
                print("'invited' value already exists in Enum")
            else:
                print(f"Error updating enum: {e}")
                # Try to see existing values
                try:
                    res = conn.execute(text("SELECT enumlabel FROM pg_enum JOIN pg_type ON pg_enum.enumtypid = pg_type.oid WHERE pg_type.typname = 'influencercampaignstatus'"))
                    print(f"Existing values: {[r[0] for r in res]}")
                except:
                    pass

if __name__ == "__main__":
    update_enum()
