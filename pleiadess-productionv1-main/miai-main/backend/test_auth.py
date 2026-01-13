from app.core.security import get_password_hash, verify_password

try:
    print("Testing password hashing...")
    pwd = "TestPassword123"
    hashed = get_password_hash(pwd)
    print(f"Hash created: {hashed}")
    
    print("Testing verification...")
    is_valid = verify_password(pwd, hashed)
    print(f"Verification: {is_valid}")
    
    print("✅ Passlib/Bcrypt works!")
except Exception as e:
    import traceback
    with open("auth_error.txt", "w") as f:
        f.write(f"Error: {e}\n")
        traceback.print_exc(file=f)
    print(f"❌ Error logged to auth_error.txt")
