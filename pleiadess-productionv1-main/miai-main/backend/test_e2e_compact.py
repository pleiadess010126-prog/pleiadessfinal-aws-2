import requests
import time
from datetime import datetime, timedelta

BASE_URL = "http://localhost:8000/api/v1"

def get_token(email, password):
    response = requests.post(f"{BASE_URL}/auth/login", data={"username": email, "password": password})
    if response.status_code == 200:
        return response.json()["access_token"]
    raise Exception(f"Login failed: {response.status_code}")

def main():
    results = []
    
    # Step 1: Login
    try:
        brand_token = get_token("brand@antigravity.com", "BrandPassword123!")
        brand_headers = {"Authorization": f"Bearer {brand_token}"}
        influencer_token = get_token("test@antigravity.com", "Password123!")
        influencer_headers = {"Authorization": f"Bearer {influencer_token}"}
        results.append("1. Login: PASS")
    except Exception as e:
        results.append(f"1. Login: FAIL - {e}")
        return results

    # Step 2: Create Campaign
    try:
        campaign_data = {
            "title": f"E2E Test {int(time.time())}",
            "description": "End-to-end testing workflow for tech reviews. Minimum 20 chars.",
            "category": "Technology",
            "budget": 5000.0,
            "start_date": (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d"),
            "end_date": (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
        }
        r = requests.post(f"{BASE_URL}/campaigns", json=campaign_data, headers=brand_headers)
        campaign_id = r.json()["id"]
        results.append(f"2. Create Campaign: PASS (ID={campaign_id})")
        
        # Publish the campaign so influencers can apply
        r = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/publish", headers=brand_headers)
        if r.status_code != 200:
            raise Exception(f"Publish failed: {r.text[:100]}")
        results.append("   Publish Campaign: PASS")
    except Exception as e:
        results.append(f"2. Create Campaign: FAIL - {e}")
        return results
    
    # Step 3: Influencer Apply
    try:
        app_data = {
            "application_message": "Hi I have a tech focused audience and would love to review your product!",
            "proposed_price": 4500.0,
            "proposed_content": "1 YouTube Video and 1 Tweet"
        }
        r = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/apply", json=app_data, headers=influencer_headers)
        if r.status_code != 200:
            raise Exception(r.text[:100])
        results.append("3. Apply: PASS")
    except Exception as e:
        results.append(f"3. Apply: FAIL - {e}")
        return results

    # Step 4: Brand Accept
    try:
        me = requests.get(f"{BASE_URL}/auth/me", headers=influencer_headers).json()
        influencer_id = me["id"]
        r = requests.put(f"{BASE_URL}/campaigns/{campaign_id}/influencers/{influencer_id}/accept", headers=brand_headers)
        if r.status_code != 200:
            raise Exception(r.text[:100])
        results.append("4. Brand Accept: PASS")
    except Exception as e:
        results.append(f"4. Brand Accept: FAIL - {e}")
        return results

    # Step 5: Influencer Accept
    try:
        accept_data = {
            "content_upload_start": (datetime.now() + timedelta(days=2)).isoformat(),
            "content_upload_end": (datetime.now() + timedelta(days=7)).isoformat()
        }
        r = requests.put(f"{BASE_URL}/campaigns/{campaign_id}/accept", json=accept_data, headers=influencer_headers)
        if r.status_code != 200:
            raise Exception(r.text[:100])
        results.append("5. Influencer Accept: PASS")
    except Exception as e:
        results.append(f"5. Influencer Accept: FAIL - {e}")
        return results

    # Step 6: Brand Pay
    try:
        r = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/influencer/{influencer_id}/pay", headers=brand_headers)
        if r.status_code != 200:
            raise Exception(r.text[:100])
        results.append("6. Brand Payment: PASS")
    except Exception as e:
        results.append(f"6. Brand Payment: FAIL - {e}")
        return results

    # Step 7: Submit Proof
    try:
        proof_form = {"platform": "Twitter", "post_url": "https://twitter.com/test/123", "views": 100, "likes": 10, "comments": 5, "shares": 2}
        r = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/proof", data=proof_form, headers=influencer_headers)
        if r.status_code != 200:
            raise Exception(r.text[:100])
        proof_id = r.json()["id"]
        results.append(f"7. Submit Proof: PASS (ID={proof_id})")
    except Exception as e:
        results.append(f"7. Submit Proof: FAIL - {e}")
        return results

    # Step 8: Verify Proof
    try:
        r = requests.put(f"{BASE_URL}/proofs/{proof_id}/verify", headers=brand_headers)
        if r.status_code != 200:
            raise Exception(r.text[:100])
        results.append("8. Verify Proof: PASS")
    except Exception as e:
        results.append(f"8. Verify Proof: FAIL - {e}")
        return results

    # Step 9: Release Payment
    try:
        r = requests.post(f"{BASE_URL}/campaigns/{campaign_id}/influencer/{influencer_id}/release-payment", headers=brand_headers)
        if r.status_code != 200:
            raise Exception(r.text[:100])
        results.append("9. Release Payment: PASS")
    except Exception as e:
        results.append(f"9. Release Payment: FAIL - {e}")
        return results

    # Step 10: Final Check
    try:
        r = requests.get(f"{BASE_URL}/campaigns/{campaign_id}", headers=influencer_headers)
        data = r.json()
        assignment = data.get("influencer_assignment", {})
        status = assignment.get("status", "N/A")
        payment = assignment.get("payment_status", "N/A")
        results.append(f"10. Final: status={status}, payment={payment}")
        if status == "completed" and payment == "released":
            results.append("\n*** ALL STEPS PASSED ***")
    except Exception as e:
        results.append(f"10. Final Check: FAIL - {e}")
    
    return results

if __name__ == "__main__":
    for line in main():
        print(line)
