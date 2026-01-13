from app.core.database import SessionLocal
from app.models.user import User
from app.core.security import verify_password, create_access_token
from app.schemas.user import Token
import json

def test_login_logic():
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.email == "test@antigravity.com").first()
        if not user:
            print("User not found")
            return
        
        print(f"Found user: {user.email}")
        
        # Test password verification
        is_valid = verify_password("Password123!", user.hashed_password)
        print(f"Password valid: {is_valid}")
        
        if not is_valid:
            return
            
        # Test token creation
        token = create_access_token(data={"sub": user.id})
        print(f"Token created: {token[:20]}...")
        
        # Test serialization
        response_data = {
            "access_token": token,
            "token_type": "bearer",
            "user": user
        }
        
        # This is what FastAPI does internally
        token_schema = Token.model_validate(response_data)
        print("Schema validation successful")
        print(token_schema.model_dump_json(indent=2))
        
    except Exception as e:
        print(f"ERROR: {type(e).__name__}: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    test_login_logic()
