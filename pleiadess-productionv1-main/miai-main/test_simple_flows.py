"""
Simplified Additional Flow Tests - Direct File Output
"""
import requests

base_url = 'http://localhost:8000/api/v1'

# Open output file
out = open('flow_results.txt', 'w', encoding='utf-8')

def log(msg):
    print(msg)
    out.write(msg + '\n')
    out.flush()

# Login
resp = requests.post(f'{base_url}/auth/login', data={'username': 'testbrand@demo.com', 'password': 'Test123!'})
brand_token = resp.json()['access_token']
brand_headers = {'Authorization': f'Bearer {brand_token}'}

resp = requests.post(f'{base_url}/auth/login', data={'username': 'testinfluencer@demo.com', 'password': 'Test123!'})
influencer_token = resp.json()['access_token']
influencer_headers = {'Authorization': f'Bearer {influencer_token}'}

log('='*60)
log('ADDITIONAL FLOWS TEST')
log('='*60)

# Create campaign
resp = requests.post(f'{base_url}/campaigns', json={'title': 'Proof Test', 'description': 'Testing proof flow completely', 'budget': 8000}, headers=brand_headers)
campaign = resp.json()
campaign_id = campaign['id']
log(f'1. Campaign {campaign_id} created')

# Activate
requests.put(f'{base_url}/campaigns/{campaign_id}', json={'status': 'active'}, headers=brand_headers)
log('2. Campaign activated')

# Apply
requests.post(f'{base_url}/campaigns/{campaign_id}/apply', json={'application_message': 'Test proof flow', 'proposed_price': 6000}, headers=influencer_headers)
log('3. Influencer applied')

# Get applicant
resp = requests.get(f'{base_url}/campaigns/{campaign_id}/applicants', headers=brand_headers)
influencer_id = resp.json()[0]['influencer_id']
log(f'4. Got applicant ID: {influencer_id}')

# Accept
requests.put(f'{base_url}/campaigns/{campaign_id}/applicants/{influencer_id}/accept', headers=brand_headers)
log('5. Brand accepted')

# Confirm dates
requests.put(f'{base_url}/campaigns/{campaign_id}/accept', json={'content_upload_start': '2025-12-28', 'content_upload_end': '2025-12-30'}, headers=influencer_headers)
log('6. Influencer confirmed dates')

# Pay
requests.post(f'{base_url}/campaigns/{campaign_id}/influencer/{influencer_id}/pay', headers=brand_headers)
log('7. Brand paid (escrow)')

# Submit proof (Form data)
log('')
log('--- PROOF SUBMISSION ---')
proof_data = {'platform': 'instagram', 'post_url': 'https://instagram.com/p/test123', 'views': '100', 'likes': '50'}
resp = requests.post(f'{base_url}/campaigns/{campaign_id}/proof', data=proof_data, headers=influencer_headers)
log(f'8. Proof submission: {resp.status_code}')
if resp.status_code in [200, 201]:
    proof = resp.json()
    proof_id = proof.get('id')
    log(f'   Proof ID: {proof_id}')
    log(f'   Status: {proof.get("status")}')
else:
    log(f'   Error: {resp.text[:200]}')
    proof_id = None

# Verify proof
log('')
log('--- PROOF VERIFICATION ---')
if proof_id:
    resp = requests.put(f'{base_url}/proofs/{proof_id}/verify', headers=brand_headers)
    log(f'9. Verify proof: {resp.status_code}')
    if resp.status_code == 200:
        log(f'   Result: {resp.json().get("message")}')
else:
    log('9. [SKIP] No proof to verify')

# Release payment
log('')
log('--- PAYMENT RELEASE ---')
resp = requests.post(f'{base_url}/campaigns/{campaign_id}/influencer/{influencer_id}/release-payment', headers=brand_headers)
log(f'10. Release payment: {resp.status_code}')
if resp.status_code == 200:
    log(f'    Result: {resp.json().get("message")}')
else:
    log(f'    Response: {resp.text[:200]}')

# Check analytics
log('')
log('--- ANALYTICS ---')
resp = requests.get(f'{base_url}/campaigns/{campaign_id}/analytics', headers=brand_headers)
log(f'11. Analytics: {resp.status_code}')
if resp.status_code == 200:
    analytics = resp.json()
    log(f'    Completed Influencers: {analytics.get("completed_influencers")}')
    log(f'    Total Views: {analytics.get("total_views")}')
    log(f'    Total Likes: {analytics.get("total_likes")}')

# Final status
log('')
log('--- FINAL STATUS ---')
resp = requests.get(f'{base_url}/my-campaigns', headers=influencer_headers)
if resp.status_code == 200:
    for ic in resp.json():
        if ic['campaign_id'] == campaign_id:
            log(f'12. Campaign Status: {ic.get("status")}')
            log(f'    Payment Status: {ic.get("payment_status")}')

log('')
log('='*60)
log('ALL ADDITIONAL FLOW TESTS COMPLETE')
log('='*60)

out.close()
print('Results also saved to flow_results.txt')
