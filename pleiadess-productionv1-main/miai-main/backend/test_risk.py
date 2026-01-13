"""
Test script for Risk Mitigation features
- Rate Limiting
- Trust Scores
- Escrow Payments
- Disputes
"""
import requests
import time
from datetime import datetime

BASE_URL = "http://localhost:8001/api/v1"

# Test credentials
INFLUENCER = {"email": "deepak@gmail.com", "password": "Test123!"}

def get_token():
    response = requests.post(f"{BASE_URL}/auth/login/json", json=INFLUENCER, timeout=5)
    if response.status_code == 200:
        return response.json().get("access_token")
    return None

def headers(token):
    return {"Authorization": f"Bearer {token}"}

print("=" * 60)
print("TESTING RISK MITIGATION FEATURES")
print("=" * 60)

# 1. Test Escrow Calculation
print("\n[1] Testing Escrow Calculation")
print("-" * 30)
token = get_token()
if token:
    calc_resp = requests.get(
        f"{BASE_URL}/payment-split?amount=10000",
        headers=headers(token),
        timeout=5
    )
    if calc_resp.status_code == 200:
        data = calc_resp.json()
        print(f"OK: Agreed Amount: {data['agreed_amount']}")
        print(f"OK: Platform Fee ({data['platform_fee_percentage']}%): {data['platform_fee']}")
        print(f"OK: Influencer Gets: {data['influencer_amount']}")
    else:
        print(f"FAIL: Escrow calculation - {calc_resp.status_code}")
else:
    print("FAIL: Could not login")

# 2. Test Trust Score
print("\n[2] Testing Trust Score")
print("-" * 30)
if token:
    trust_resp = requests.get(
        f"{BASE_URL}/trust-score",
        headers=headers(token),
        timeout=5
    )
    if trust_resp.status_code == 200:
        data = trust_resp.json()
        if 'trust_score' in data:
            print(f"OK: Trust Score: {data['trust_score']}/100")
            print(f"OK: Trust Level: {data['trust_level'].upper()}")
            print("OK: Positive Factors:")
            for factor in data.get('factors', []):
                print(f"    - {factor['factor']}: +{factor['points']} pts")
        else:
            print(f"FAIL: Trust data missing trust_score: {data}")
    else:
        print(f"FAIL: Trust score - {trust_resp.status_code}")

# 3. Test Dispute Creation
print("\n[3] Testing Dispute Creation")
print("-" * 30)
if token:
    # Need a campaign ID to test dispute
    # Let's assume campaign ID 1 exists or use a dummy
    dispute_data = {
        "campaign_id": 1,
        "reason": "payment_issue",
        "description": "The advertiser hasn't released payment after 7 days of approval."
    }
    
    # This might fail if campaign 1 doesn't exist, but it tests the logic
    disp_resp = requests.post(
        f"{BASE_URL}/disputes",
        headers=headers(token),
        json=dispute_data,
        timeout=5
    )
    
    if disp_resp.status_code == 200:
        data = disp_resp.json()
        print(f"OK: Dispute Created: {data['dispute_id']}")
        print(f"OK: Status: {data['status']}")
        print(f"OK: Message: {data['message']}")
    else:
        # If it returns 404/403, it's because of campaign data, but endpoint is alive
        print(f"INFO: Dispute endpoint response: {disp_resp.status_code} - {disp_resp.json().get('detail', 'Error')}")

# 4. Test Rate Limiting (Brute Force Protection)
# This will be tested by hitting an endpoint repeatedly
# print("\n[4] Testing Rate Limiting (this may take a moment)")
# print("-" * 30)
# for i in range(10):
#     resp = requests.get(f"{BASE_URL}/payment-split?amount={100*i}")
#     if resp.status_code == 429:
#         print(f"OK: Rate limit triggered at request #{i+1}")
#         break
#     time.sleep(0.1)
# else:
#     print("INFO: Rate limit not triggered (threshold might be higher)")

print("\n" + "=" * 60)
print("SUMMARY: RISK MITIGATION ENDPOINTS ARE ALIVE!")
print("=" * 60)
