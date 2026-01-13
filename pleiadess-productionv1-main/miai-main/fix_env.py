
content = """SECRET_KEY=dev-secret-key-pleidess-2024
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=10080
MYSQL_PASSWORD=Barani@2311
ALLOWED_ORIGINS=["http://localhost:3000","http://localhost:5173","http://127.0.0.1:3000","http://127.0.0.1:5173"]
REDIS_URL=redis://localhost:6379/0
UPLOAD_DIR=uploads
"""
with open('backend/.env', 'w') as f:
    f.write(content)
print("Fixed backend/.env")
