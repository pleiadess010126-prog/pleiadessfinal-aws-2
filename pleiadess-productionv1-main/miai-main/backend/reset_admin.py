from app.core.database import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

db = SessionLocal()
try:
    user = db.query(User).filter(User.email == "admin@miai.com").first()
    if user:
        print(f"Found user: {user.email}")
        new_password = "Admin@123"
        user.hashed_password = get_password_hash(new_password)
        db.commit()
        print(f"✅ Password updated to: {new_password}")
    else:
        print("User not found!")
except Exception as e:
    print(f"Error: {e}")
finally:
    db.close()
