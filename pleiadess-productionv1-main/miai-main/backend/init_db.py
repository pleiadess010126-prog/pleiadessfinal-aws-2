"""
Initialize database tables
"""
from app.core.database import engine
from app.models import user, campaign, kyc, review, payment

print("Creating all database tables...")
try:
    # Import Base from user model
    user.Base.metadata.create_all(bind=engine)
    print("SUCCESS: All tables created!")
    
    # List tables
    from sqlalchemy import inspect
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print(f"Tables in database: {tables}")
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
