"""
Test database connection script
"""
import os
import sys

# Add the backend directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from app.core.config import settings
    from app.core.database import engine
    from sqlalchemy import text
    
    print(f"Testing database connection...")
    print(f"Database URL: {settings.DATABASE_URL}")
    
    # Try to connect and execute a simple query
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print(f"Database connection successful!")
        
        # Check if tables exist
        if settings.DATABASE_URL.startswith("sqlite"):
            result = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table'"))
        elif settings.DATABASE_URL.startswith("mysql"):
            result = conn.execute(text("SHOW TABLES"))
        else:  # PostgreSQL
            result = conn.execute(text("SELECT tablename FROM pg_tables WHERE schemaname='public'"))
        
        tables = result.fetchall()
        if tables:
            print(f"Found {len(tables)} tables:")
            for table in tables[:15]:  # Show first 15 tables
                print(f"   - {table[0]}")
            if len(tables) > 15:
                print(f"   ... and {len(tables) - 15} more tables")
        else:
            print("No tables found in database. Database may need to be initialized.")
        
        print("\nDatabase connection test completed successfully!")
        
except Exception as e:
    print(f"Database connection failed!")
    print(f"Error: {str(e)}")
    print(f"\nPlease check:")
    print("1. Database server is running")
    print("2. DATABASE_URL in .env is correct")
    print("3. Database exists and user has access")
    sys.exit(1)
