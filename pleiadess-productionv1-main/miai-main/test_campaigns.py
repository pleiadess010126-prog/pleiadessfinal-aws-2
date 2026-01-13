import requests
import json

API_URL = "http://localhost:8000"

# 1. Login as Admin
login_data = {
    'username': 'admin@miai.com',
    'password': 'Admin@123'
}

print("1. Logging in...")
try:
    auth_resp = requests.post(f"{API_URL}/api/v1/auth/login", data=login_data)
    if auth_resp.status_code != 200:
        print(f"Login Failed: {auth_resp.text}")
        exit(1)
        
    token = auth_resp.json()['access_token']
    print("✅ Login successful")
    
    # 2. Check Campaigns Endpoint
    headers = {
        'Authorization': f"Bearer {token}",
        'Content-Type': 'application/json'
    }
    
    print("\n2. Getting campaigns...")
    camp_resp = requests.get(f"{API_URL}/api/v1/campaigns", headers=headers)
    
    if camp_resp.status_code == 200:
        print(f"✅ Campaigns API working! Count: {len(camp_resp.json())}")
    else:
        print(f"❌ Campaigns API Failed: {camp_resp.status_code}")
        print(f"Response: {camp_resp.text}")

except Exception as e:
    print(f"Error: {e}")
