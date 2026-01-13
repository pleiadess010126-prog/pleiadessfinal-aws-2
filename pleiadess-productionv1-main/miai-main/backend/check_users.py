from app.core.database import SessionLocal
from app.models.user import User

db = SessionLocal()
try:
    users = db.query(User).all()
    print(f"Users in database: {len(users)}")
    if users:
        for user in users:
            print(f"  - {user.email} ({user.role})")
    else:
        print("NO USERS FOUND!")
        print("\nThe database is empty. You need to:")
        print("1. Import schema.sql into MySQL")
        print("2. Or create a user manually")
finally:
    db.close()
