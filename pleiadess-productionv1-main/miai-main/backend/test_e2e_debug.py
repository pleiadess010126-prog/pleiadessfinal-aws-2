import requests
import time
from datetime import datetime, timedelta

BASE_URL = "http://localhost:8000/api/v1"

def get_token(email, password):
    response = requests.post(f"{BASE_URL}/auth/login", data={"username": email, "password": password})
    if response.status_code == 200:
        return response.json()["access_token"]
    raise Exception(f"Login failed: {response.status_code}")

print("1. Login...")
brand_token = get_token("brand@antigravity.com", "BrandPassword123!")
brand_headers = {"Authorization": f"Bearer {brand_token}"}
influencer_token = get_token("test@antigravity.com", "Password123!")
influencer_headers = {"Authorization": f"Bearer {influencer_token}"}
print("[PASS] Login")

print("\n2. Create Campaign...")
campaign_data = {
    "title": f"Debug E2E {int(time.time())}",
    "description": "End-to-end testing workflow for tech reviews. Minimum 20 chars.",
    "category": "Technology",
    "budget": 5000.0,
    "start_date": (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d"),
    "end_date": (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
}
r = requests.post(f"{BASE_URL}/campaigns", json=campaign_data, headers=brand_headers)
print(f"   Status: {r.status_code}")
campaign_id = r.json()["id"]
print(f"[PASS] Campaign ID: {campaign_id}")

print("\n3. Publish Campaign...")
r = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/publish", headers=brand_headers)
print(f"   Status: {r.status_code}")
if r.status_code != 200:
    print(f"   Error: {r.text[:200]}")
else:
    print("[PASS] Published")

print("\n4. Get Influencer ID...")
me = requests.get(f"{BASE_URL}/auth/me", headers=influencer_headers).json()
influencer_id = me["id"]
print(f"[PASS] Influencer ID: {influencer_id}")

print("\n5. Apply to Campaign...")
app_data = {
    "application_message": "Hi I have a tech focused audience and would love to review your product!",
    "proposed_price": 4500.0,
    "proposed_content": "1 YouTube Video and 1 Tweet"
}
r = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/apply", json=app_data, headers=influencer_headers)
print(f"   Status: {r.status_code}")
if r.status_code != 200:
    print(f"   Error: {r.text[:200]}")
else:
    print("[PASS] Applied")

print("\n6. Brand Accept Influencer...")
r = requests.put(f"{BASE_URL}/campaigns/{campaign_id}/applicants/{influencer_id}/accept", headers=brand_headers)
print(f"   Status: {r.status_code}")
if r.status_code != 200:
    print(f"   Error: {r.text[:200]}")
else:
    print("[PASS] Accepted")

print("\n7. Check status after accept...")
# After brand accepts application, influencer is already ACCEPTED
# (The /accept endpoint is for INVITATION flow, not APPLICATION flow)
r = requests.get(f"{BASE_URL}/my-campaigns", headers=influencer_headers)
if r.status_code == 200:
    campaigns = r.json()
    for c in campaigns:
        if c["campaign_id"] == campaign_id:
            print(f"   Current status: {c['status']}")
            break
print("[INFO] Skipping influencer accept - already ACCEPTED via application flow")

print("\n8. Brand Make Payment...")
r = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/influencer/{influencer_id}/pay", headers=brand_headers)
print(f"   Status: {r.status_code}")
if r.status_code != 200:
    print(f"   Error: {r.text[:200]}")
else:
    print("[PASS] Payment in Escrow")

print("\n9. Submit Proof...")
proof_form = {"platform": "Twitter", "post_url": "https://twitter.com/test/123", "views": 100, "likes": 10, "comments": 5, "shares": 2}
r = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/proof", data=proof_form, headers=influencer_headers)
print(f"   Status: {r.status_code}")
if r.status_code != 200:
    print(f"   Error: {r.text[:200]}")
else:
    proof_id = r.json()["id"]
    print(f"[PASS] Proof ID: {proof_id}")

    print("\n10. Verify Proof...")
    r = requests.put(f"{BASE_URL}/proofs/{proof_id}/verify", headers=brand_headers)
    print(f"   Status: {r.status_code}")
    if r.status_code != 200:
        print(f"   Error: {r.text[:200]}")
    else:
        print("[PASS] Verified")

    print("\n11. Release Payment...")
    r = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/influencer/{influencer_id}/release-payment", headers=brand_headers)
    print(f"   Status: {r.status_code}")
    if r.status_code != 200:
        print(f"   Error: {r.text[:200]}")
    else:
        print("[PASS] Payment Released")

print("\n12. Final Status...")
r = requests.get(f"{BASE_URL}/campaigns/{campaign_id}", headers=influencer_headers)
data = r.json()
assignment = data.get("influencer_assignment", {})
print(f"   Status: {assignment.get('status', 'N/A')}")
print(f"   Payment: {assignment.get('payment_status', 'N/A')}")
if assignment.get('status') == 'completed' and assignment.get('payment_status') == 'released':
    print("\n*** ALL STEPS PASSED ***")
