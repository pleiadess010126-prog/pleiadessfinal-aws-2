
import requests
import json

BASE_URL = "http://localhost:8000/api/v1"

# Login as influencer
payload = {"email": "influencer1_vellore@miai.com", "password": "Test123!"}
response = requests.post(f"{BASE_URL}/auth/login/json", json=payload)

if response.status_code == 200:
    token = response.json().get("access_token")
    headers = {"Authorization": f"Bearer {token}"}
    
    # Try to accept campaign 53
    campaign_id = 53
    accept_data = {
        "content_upload_start": "2025-12-26",
        "content_upload_end": "2026-01-05"
    }
    
    res = requests.put(f"{BASE_URL}/campaigns/{campaign_id}/accept", headers=headers, json=accept_data)
    print(f"Status: {res.status_code}")
    print(f"Response: {res.text}")
else:
    print(f"Login failed: {response.status_code} {response.text}")
