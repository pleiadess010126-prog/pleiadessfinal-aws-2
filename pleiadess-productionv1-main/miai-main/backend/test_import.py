import traceback
import sys

try:
    print("Testing config import...")
    from app.core.config import settings
    print("[OK] Config loaded successfully")
    print(f"  Database URL: {settings.DATABASE_URL}")
    print(f"  Project: {settings.PROJECT_NAME}")
    
    print("\nTesting database import...")
    from app.core.database import engine
    print("[OK] Database engine created")
    
    print("\nTesting API router import...")
    from app.api.v1 import api_router
    print("[OK] API router loaded")
    
    print("\nTesting main app import...")
    from app.main import app
    print("[OK] Main app loaded successfully")
    print("\n[SUCCESS] ALL IMPORTS SUCCESSFUL!")
    
except Exception as e:
    print(f"\n[ERROR]:")
    traceback.print_exc()
    sys.exit(1)
