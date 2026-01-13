"""
Test registration directly in Python to see actual error
"""
import sys
sys.path.insert(0, 'backend')

from app.core.database import SessionLocal
from app.models.user import User, UserRole
from app.core.security import get_password_hash

print("=" * 70)
print("🧪 TESTING USER CREATION")
print("=" * 70)

db = SessionLocal()

try:
    print("\n1. Checking database connection...")
    db.execute("SELECT 1")
    print("   ✅ Database connected")
    
    print("\n2. Attemp to create a test user...")
    
    # Create test user
    test_user = User(
        email="diagnostic@test.com",
        hashed_password=get_password_hash("Test123456"),
        full_name="Diagnostic Test",
        role=UserRole.INFLUENCER,
        preferred_language="en",
        is_active=True
    )
    
    db.add(test_user)
    db.commit()
    
    print("   ✅ User created successfully!")
    print(f"   User ID: {test_user.id}")
    
    # Clean up
    db.delete(test_user)
    db.commit()
    print("   ✅ Test user deleted (cleanup)")
    
    print("\n" + "=" * 70)
    print("✅ REGISTRATION SHOULD WORK!")
    print("=" * 70)
    print("\nThe database structure is correct.")
    print("The 500 error might be in the API endpoint logic.")
    
except Exception as e:
    print(f"\n❌ ERROR FOUND: {str(e)}")
    print(f"\nError Type: {type(e).__name__}")
    
    import traceback
    print("\nFull traceback:")
    traceback.print_exc()
    
    print("\n" + "=" * 70)
    print("💡 THIS IS THE CAUSE OF THE 500 ERROR!")
    print("=" * 70)
    
finally:
    db.close()
