import requests
import json
import time
from datetime import datetime, timedelta

BASE_URL = "http://localhost:8000/api/v1"

def get_token(email, password):
    url = f"{BASE_URL}/auth/login"
    data = {"username": email, "password": password}
    response = requests.post(url, data=data)
    if response.status_code == 200:
        return response.json()["access_token"]
    else:
        response = requests.post(f"{BASE_URL}/auth/login/json", json=data)
        if response.status_code == 200:
            return response.json()["access_token"]
        raise Exception(f"Login failed for {email}: {response.text}")

def run_test():
    print("=" * 60)
    print("END-TO-END CAMPAIGN FLOW TEST")
    print("=" * 60)
    
    # 1. Login
    print("\n[STEP 1] Logging in...")
    try:
        brand_token = get_token("brand@antigravity.com", "BrandPassword123!")
        brand_headers = {"Authorization": f"Bearer {brand_token}"}
        print("  OK - Brand Logged In")
        
        influencer_token = get_token("test@antigravity.com", "Password123!")
        influencer_headers = {"Authorization": f"Bearer {influencer_token}"}
        print("  OK - Influencer Logged In")
    except Exception as e:
        print(f"  FAIL - Login Error: {e}")
        return

    # 2. Advertiser Creates Campaign
    print("\n[STEP 2] Brand creating campaign...")
    campaign_data = {
        "title": f"E2E Test Campaign {int(time.time())}",
        "description": "This is a detailed description for our end-to-end testing workflow. We need high quality tech reviews.",
        "category": "Technology",
        "budget": 5000.0,
        "start_date": (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d"),
        "end_date": (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
    }
    response = requests.post(f"{BASE_URL}/campaigns", json=campaign_data, headers=brand_headers)
    if response.status_code != 200:
        print(f"  FAIL - {response.text}")
        return
    campaign_id = response.json()["id"]
    print(f"  OK - Campaign Created (ID: {campaign_id})")

    # 3. Influencer Applies
    print("\n[STEP 3] Influencer applying to campaign...")
    app_data = {
        "application_message": "Hi, I have a tech focused audience and would love to review your product!",
        "proposed_price": 4500.0,
        "proposed_content": "1 YouTube Video + 1 Tweet"
    }
    response = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/apply", json=app_data, headers=influencer_headers)
    if response.status_code != 200:
        print(f"  FAIL - {response.text}")
        return
    print("  OK - Application Sent")

    # 4. Brand Accepts Influencer
    print("\n[STEP 4] Brand accepting influencer...")
    me_response = requests.get(f"{BASE_URL}/auth/me", headers=influencer_headers)
    influencer_id = me_response.json()["id"]
    
    response = requests.put(f"{BASE_URL}/campaigns/{campaign_id}/influencers/{influencer_id}/accept", headers=brand_headers)
    if response.status_code != 200:
        print(f"  FAIL - {response.text}")
        return
    print("  OK - Influencer Accepted by Brand")

    # 5. Influencer Accepts Invitation
    print("\n[STEP 5] Influencer setting upload dates...")
    accept_data = {
        "content_upload_start": (datetime.now() + timedelta(days=2)).isoformat(),
        "content_upload_end": (datetime.now() + timedelta(days=7)).isoformat()
    }
    response = requests.put(f"{BASE_URL}/campaigns/{campaign_id}/accept", json=accept_data, headers=influencer_headers)
    if response.status_code != 200:
        print(f"  FAIL - {response.text}")
        return
    print("  OK - Invitation Accepted by Influencer")

    # 6. Brand Makes Payment (Escrow)
    print("\n[STEP 6] Brand making payment (Escrow)...")
    response = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/influencer/{influencer_id}/pay", headers=brand_headers)
    if response.status_code != 200:
        print(f"  FAIL - {response.text}")
        return
    print("  OK - Payment held in Escrow")

    # 7. Influencer Submits Proof
    print("\n[STEP 7] Influencer submitting posting proof...")
    proof_form = {
        "platform": "Twitter",
        "post_url": "https://twitter.com/testinfluencer/status/123456789",
        "caption": "Check out this amazing new product! #TechReview #Ad",
        "views": "1500",
        "likes": "120",
        "comments": "15",
        "shares": "5",
        "posted_at": datetime.now().isoformat()
    }
    response = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/proof", data=proof_form, headers=influencer_headers)
    if response.status_code != 200:
        print(f"  FAIL - {response.text}")
        return
    proof_id = response.json()["id"]
    print(f"  OK - Proof Submitted (ID: {proof_id})")

    # 8. Brand Verifies Proof
    print("\n[STEP 8] Brand verifying proof...")
    response = requests.put(f"{BASE_URL}/proofs/{proof_id}/verify", headers=brand_headers)
    if response.status_code != 200:
        print(f"  FAIL - {response.text}")
        return
    print("  OK - Proof Verified by Brand")
    
    # 9. Brand Releases Payment
    print("\n[STEP 9] Brand releasing payment to influencer...")
    response = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/influencer/{influencer_id}/release-payment", headers=brand_headers)
    if response.status_code != 200:
        print(f"  FAIL - {response.text}")
        return
    print("  OK - Payment Released to Influencer")

    # 10. Final Verification
    print("\n[STEP 10] Verifying final status...")
    response = requests.get(f"{BASE_URL}/campaigns/{campaign_id}", headers=influencer_headers)
    final_data = response.json()
    assignment = final_data.get("influencer_assignment")
    if assignment:
        print(f"  Final Status: {assignment['status']}")
        print(f"  Payment Status: {assignment.get('payment_status')}")
        if assignment['status'] == 'completed' and assignment.get('payment_status') == 'released':
            print("\n" + "=" * 60)
            print("SUCCESS: FULL END-TO-END FLOW COMPLETED!")
            print("=" * 60)
        else:
            print(f"\n  WARNING: Flow finished but status is: {assignment['status']}")
    else:
        print("  FAIL - Could not find assignment in response")

if __name__ == "__main__":
    run_test()
