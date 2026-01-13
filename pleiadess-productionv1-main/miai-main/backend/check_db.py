import sys
import logging
from sqlalchemy import create_engine, text, inspect
from app.core.config import settings

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def check_db_status():
    print(f"Checking database connection...")
    # Hide credentials in URL print
    safe_url = settings.DATABASE_URL.split('@')[-1]
    print(f"URL: {safe_url}")
    
    try:
        engine = create_engine(settings.DATABASE_URL)
        with engine.connect() as connection:
            print("✅ Connection successful!")
            
            inspector = inspect(engine)
            tables = inspector.get_table_names()
            
            if 'users' in tables:
                print("✅ 'users' table exists.")
                
                # Check columns
                columns = inspector.get_columns('users')
                with open("columns.txt", "w") as f:
                    f.write(f"Users table has {len(columns)} columns:\n")
                    for col in columns:
                        f.write(f"- {col['name']} ({col['type']})\n")
                print("✅ Columns written to columns.txt")
            else:
                print("❌ 'users' table NOT found.")
                print("   Run: alembic upgrade head")
                
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        if "Unknown database" in str(e):
             print(f"   The database '{settings.MYSQL_DATABASE}' does not exist.")

if __name__ == "__main__":
    check_db_status()
