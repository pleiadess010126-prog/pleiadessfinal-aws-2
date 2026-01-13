import requests

# Login as influencer
login_response = requests.post(
    "http://localhost:8000/api/v1/auth/login/json",
    json={"email": "deepak@gmail.com", "password": "Test123!"}
)

if login_response.status_code == 200:
    token = login_response.json().get("access_token")
    print(f"Login successful! Token: {token[:30]}...")
    
    # Get campaigns
    campaigns_response = requests.get(
        "http://localhost:8000/api/v1/campaigns",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    if campaigns_response.status_code == 200:
        data = campaigns_response.json()
        campaigns = data.get("campaigns", [])
        print(f"\nTotal campaigns found: {len(campaigns)}")
        print(f"Total in DB: {data.get('total', 'N/A')}")
        
        if campaigns:
            print("\nFirst 3 campaigns:")
            for c in campaigns[:3]:
                print(f"  - {c['title']} (Budget: {c['budget']}, Status: {c['status']})")
        else:
            print("No campaigns returned!")
    else:
        print(f"Campaigns API failed: {campaigns_response.status_code}")
        print(campaigns_response.text)
else:
    print(f"Login failed: {login_response.status_code}")
    print(login_response.text)
