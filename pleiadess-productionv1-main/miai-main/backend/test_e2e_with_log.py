import requests
import json
import time
from datetime import datetime, timedelta

BASE_URL = "http://localhost:8000/api/v1"
LOG_FILE = "e2e_test_results.log"

def log(msg):
    print(msg)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(msg + "\n")

def get_token(email, password):
    url = f"{BASE_URL}/auth/login"
    data = {"username": email, "password": password}
    response = requests.post(url, data=data)
    if response.status_code == 200:
        return response.json()["access_token"]
    raise Exception(f"Login failed: {response.text}")

def run_test():
    # Clear log file
    open(LOG_FILE, "w", encoding="utf-8").close()
    
    log("=" * 60)
    log("END-TO-END CAMPAIGN FLOW TEST")
    log("=" * 60)
    
    # 1. Login
    log("\n[STEP 1] Logging in...")
    try:
        brand_token = get_token("brand@antigravity.com", "BrandPassword123!")
        brand_headers = {"Authorization": f"Bearer {brand_token}"}
        log("  [OK] Brand Logged In")
        
        influencer_token = get_token("test@antigravity.com", "Password123!")
        influencer_headers = {"Authorization": f"Bearer {influencer_token}"}
        log("  [OK] Influencer Logged In")
    except Exception as e:
        log(f"  [FAIL] Login Error: {e}")
        return False

    # 2. Advertiser Creates Campaign
    log("\n[STEP 2] Brand creating campaign...")
    campaign_data = {
        "title": f"E2E Test {int(time.time())}",
        "description": "End-to-end testing workflow for tech reviews. Minimum 20 chars needed.",
        "category": "Technology",
        "budget": 5000.0,
        "start_date": (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d"),
        "end_date": (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
    }
    response = requests.post(f"{BASE_URL}/campaigns", json=campaign_data, headers=brand_headers)
    if response.status_code != 200:
        log(f"  [FAIL] Create campaign: {response.text[:200]}")
        return False
    campaign_id = response.json()["id"]
    log(f"  [OK] Campaign Created (ID: {campaign_id})")

    # 3. Influencer Applies
    log("\n[STEP 3] Influencer applying...")
    app_data = {
        "application_message": "Hi I have a tech focused audience and would love to review your product!",
        "proposed_price": 4500.0,
        "proposed_content": "1 YouTube Video and 1 Tweet"
    }
    response = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/apply", json=app_data, headers=influencer_headers)
    if response.status_code != 200:
        log(f"  [FAIL] Apply: {response.text[:200]}")
        return False
    log("  [OK] Application Sent")

    # 4. Brand Accepts Influencer
    log("\n[STEP 4] Brand accepting influencer...")
    me_response = requests.get(f"{BASE_URL}/auth/me", headers=influencer_headers)
    influencer_id = me_response.json()["id"]
    
    response = requests.put(f"{BASE_URL}/campaigns/{campaign_id}/influencers/{influencer_id}/accept", headers=brand_headers)
    if response.status_code != 200:
        log(f"  [FAIL] Accept: {response.text[:200]}")
        return False
    log("  [OK] Influencer Accepted")

    # 5. Influencer Accepts Invitation
    log("\n[STEP 5] Influencer accepting invitation...")
    accept_data = {
        "content_upload_start": (datetime.now() + timedelta(days=2)).isoformat(),
        "content_upload_end": (datetime.now() + timedelta(days=7)).isoformat()
    }
    response = requests.put(f"{BASE_URL}/campaigns/{campaign_id}/accept", json=accept_data, headers=influencer_headers)
    if response.status_code != 200:
        log(f"  [FAIL] Accept invitation: {response.text[:200]}")
        return False
    log("  [OK] Invitation Accepted")

    # 6. Brand Makes Payment
    log("\n[STEP 6] Brand making payment...")
    response = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/influencer/{influencer_id}/pay", headers=brand_headers)
    if response.status_code != 200:
        log(f"  [FAIL] Payment: {response.text[:200]}")
        return False
    log("  [OK] Payment in Escrow")

    # 7. Influencer Submits Proof
    log("\n[STEP 7] Influencer submitting proof...")
    proof_form = {
        "platform": "Twitter",
        "post_url": "https://twitter.com/testinfluencer/status/123456789",
        "caption": "Amazing product review TechReview Ad",
        "views": "1500",
        "likes": "120",
        "comments": "15",
        "shares": "5"
    }
    response = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/proof", data=proof_form, headers=influencer_headers)
    if response.status_code != 200:
        log(f"  [FAIL] Submit proof: {response.text[:200]}")
        return False
    proof_id = response.json()["id"]
    log(f"  [OK] Proof Submitted (ID: {proof_id})")

    # 8. Brand Verifies Proof
    log("\n[STEP 8] Brand verifying proof...")
    response = requests.put(f"{BASE_URL}/proofs/{proof_id}/verify", headers=brand_headers)
    if response.status_code != 200:
        log(f"  [FAIL] Verify: {response.text[:200]}")
        return False
    log("  [OK] Proof Verified")
    
    # 9. Brand Releases Payment
    log("\n[STEP 9] Brand releasing payment...")
    response = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/influencer/{influencer_id}/release-payment", headers=brand_headers)
    if response.status_code != 200:
        log(f"  [FAIL] Release: {response.text[:200]}")
        return False
    log("  [OK] Payment Released")

    # 10. Final Status
    log("\n[STEP 10] Final verification...")
    response = requests.get(f"{BASE_URL}/campaigns/{campaign_id}", headers=influencer_headers)
    assignment = response.json().get("influencer_assignment", {})
    log(f"  Final Status: {assignment.get('status', 'N/A')}")
    log(f"  Payment Status: {assignment.get('payment_status', 'N/A')}")
    
    if assignment.get('status') == 'completed' and assignment.get('payment_status') == 'released':
        log("\n" + "=" * 60)
        log("SUCCESS: FULL END-TO-END FLOW COMPLETED!")
        log("=" * 60)
        return True
    else:
        log("\n  [WARNING] Unexpected final status")
        return False

if __name__ == "__main__":
    success = run_test()
    print(f"\nTest result: {'PASSED' if success else 'FAILED'}")
