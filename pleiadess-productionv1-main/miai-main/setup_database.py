
"""
Setup complete database - Create DB and Tables
"""
import pymysql
import sys

# Windows console fix for unicode, if needed, or just avoid unicode
try:
    sys.stdout.reconfigure(encoding='utf-8')
except:
    pass

print("=" * 70)
print(" PLEIDESS DATABASE SETUP")
print("=" * 70)

# Step 1: Create Database
print("\n Step 1: Creating database 'pleidess_db'...")

try:
    # Connect without specifying database
    connection = pymysql.connect(
        host='localhost',
        port=3306,
        user='root',
        password='Barani@2311', 
        charset='utf8mb4'
    )
    
    cursor = connection.cursor()
    
    # Create database
    cursor.execute("CREATE DATABASE IF NOT EXISTS pleidess_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
    print(" Database 'pleidess_db' created!")
    
    cursor.close()
    connection.close()
    
    # Step 2: Create tables using SQLAlchemy
    print("\n Step 2: Creating tables...")
    
    sys.path.insert(0, 'backend')
    from app.core.database import Base, engine
    from app.models.campaign import PostingProof, CampaignAnalytics, CampaignContent
    from app.models.user import User
    
    Base.metadata.create_all(bind=engine)
    
    print(" All tables created!")
    
    print("\n" + "=" * 70)
    print(" DATABASE SETUP COMPLETE!")
    print("=" * 70)
    
    print("\n Created:")
    print("   Database: pleidess_db")
    print("   All required tables")
    
    print("\n Next steps:")
    print("   1. Restart backend: python -m uvicorn app.main:app --reload")
    print("   2. Visit http://localhost:5173")
    
except pymysql.err.OperationalError as e:
    print(f"\n MySQL Connection Error: {str(e)}")
    print("\n Make sure:")
    print("   MySQL server is running")
    print("   MySQL root password is correct (update script if needed)")
    sys.exit(1)
    
except Exception as e:
    print(f"\n Error: {str(e)}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
