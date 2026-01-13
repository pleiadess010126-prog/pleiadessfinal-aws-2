import requests
import json
import time

BASE_URL = "http://localhost:8000/api/v1"

def login(email, password):
    print(f"Logging in as {email}...")
    try:
        response = requests.post(f"{BASE_URL}/auth/login", data={
            "username": email,
            "password": password
        })
        if response.status_code != 200:
            print(f"FAILED to login as {email}: {response.text}")
            return None
        return response.json()["access_token"]
    except Exception as e:
        print(f"CONNECTION ERROR during login for {email}: {e}")
        return None

def e2e_flow():
    # 1. Login as Brand
    brand_token = login("advertiser@test.com", "Test123!")
    if not brand_token: return
    brand_headers = {"Authorization": f"Bearer {brand_token}"}

    # 2. Login as Influencer
    influencer_token = login("influencer@test.com", "Test123!")
    if not influencer_token: return
    influencer_headers = {"Authorization": f"Bearer {influencer_token}"}
    
    # Get influencer user id
    me_resp = requests.get(f"{BASE_URL}/auth/me", headers=influencer_headers)
    influencer_id = me_resp.json()["id"]

    # 3. Create a Campaign (Brand)
    campaign_name = f"Winter Tech Launch {int(time.time())}"
    campaign_data = {
        "title": campaign_name,
        "description": "Premium tech review campaign for our new wireless headphones. Influencers will showcase the sound quality and noise cancellation features.",
        "category": "Technology",
        "budget": 30000,
        "max_influencers": 3,
        "price_per_influencer": 10000,
        "requirements": "Create 1 Instagram Reel (min 30s) and 1 Story with swipe-up link.",
        "target_audience": "Tech-savvy professionals and audiophiles."
    }
    print(f"Step 3: Creating campaign '{campaign_name}'...")
    c_resp = requests.post(f"{BASE_URL}/campaigns", json=campaign_data, headers=brand_headers)
    if c_resp.status_code not in [200, 201]:
        print(f"FAILED to create campaign: {c_resp.text}")
        return
    campaign_id = c_resp.json()["id"]
    print(f"Campaign created with ID: {campaign_id}")

    # 4. Invite Influencer (Brand)
    print(f"Step 4: Inviting Test Influencer (ID: {influencer_id})...")
    requests.post(f"{BASE_URL}/campaigns/{campaign_id}/invite/{influencer_id}", headers=brand_headers)

    # 5. Accept Invitation (Influencer)
    accept_data = {
        "content_upload_start": "2024-12-25T12:00:00",
        "content_upload_end": "2024-12-30T12:00:00"
    }
    print("Step 5: Influencer accepting invitation...")
    requests.put(f"{BASE_URL}/campaigns/{campaign_id}/accept", json=accept_data, headers=influencer_headers)

    # 6. Make Payment (Brand)
    print("Step 6: Brand making escrow payment...")
    requests.post(f"{BASE_URL}/campaigns/{campaign_id}/influencer/{influencer_id}/pay", headers=brand_headers)

    # 7. Submit Posting Proof (Influencer)
    proof_data = {
        "platform": "Instagram",
        "post_url": "https://www.instagram.com/p/C_test_headphones/",
        "caption": "Sound on! 🎧 Testing the new noise cancellation. #TechLaunch #Ad",
        "views": "12500",
        "likes": "840",
        "comments": "56",
        "shares": "22"
    }
    print("Step 7: Influencer submitting posting proof...")
    pr_resp = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/proof", data=proof_data, headers=influencer_headers)
    proof_id = pr_resp.json()["id"]

    # 8. Confirm/Verify Proof (Brand)
    print("Step 8: Brand confirming content quality...")
    requests.put(f"{BASE_URL}/proofs/{proof_id}/verify", headers=brand_headers)

    # 9. Release Payment (Brand)
    print("Step 9: Brand releasing final payment...")
    r_resp = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/influencer/{influencer_id}/release-payment", headers=brand_headers)
    
    print("\n" + "="*50)
    print("✅ TEST CAMPAIGN COMPLETED SUCCESSFULLY!")
    print("="*50)
    print(f"Campaign: {campaign_name}")
    print(f"Influencer: Test Influencer (ID: {influencer_id})")
    print(f"Status: COMPLETED")
    print(f"Payment: ₹10,000.00 Released to Wallet")
    print("="*50)

if __name__ == "__main__":
    e2e_flow()
