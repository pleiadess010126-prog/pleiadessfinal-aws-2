env_content = """DATABASE_URL=sqlite:///./miai.db
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=10080
GOOGLE_CLIENT_ID=
GOOGLE_CLIENT_SECRET=
FACEBOOK_CLIENT_ID=
FACEBOOK_CLIENT_SECRET=
TWITTER_CLIENT_ID=
TWITTER_CLIENT_SECRET=
LINKEDIN_CLIENT_ID=
LINKEDIN_CLIENT_SECRET=
"""

with open('.env', 'w') as f:
    f.write(env_content)

print("Created .env file successfully")
print("\nContents:")
with open('.env', 'r') as f:
    print(f.read())
