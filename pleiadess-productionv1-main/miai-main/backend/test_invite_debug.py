import requests
import json

base_url = "http://localhost:8000/api/v1"

def test_invite():
    # 1. Login
    login_data = {"email": "brand@antigravity.com", "password": "BrandPassword123!"}
    r = requests.post(f"{base_url}/auth/login/json", json=login_data)
    if r.status_code != 200:
        print(f"Login failed: {r.text}")
        return
    
    token = r.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}", "Origin": "http://localhost:5173"}
    
    # 2. Try POST invite
    # Use campaign ID 1 and influencer ID 1
    campaign_id = 1
    influencer_id = 1
    
    print(f"Testing POST invite for campaign {campaign_id}, influencer {influencer_id}...")
    r = requests.post(f"{base_url}/campaigns/{campaign_id}/invite/{influencer_id}", headers=headers)
    
    print(f"Status Code: {r.status_code}")
    print(f"Response: {r.text}")
    print("Headers:")
    for k, v in r.headers.items():
        if 'access-control' in k.lower() or 'origin' in k.lower():
            print(f"  {k}: {v}")

if __name__ == "__main__":
    test_invite()
