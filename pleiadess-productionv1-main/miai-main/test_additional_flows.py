"""
Additional E2E Flow Tests:
1. Influencer submits proof of work
2. Brand verifies/approves the proof
3. Payment is released to influencer
4. Campaign marked as complete
"""

import requests
from datetime import datetime

base_url = 'http://localhost:8000/api/v1'

def test_additional_flows():
    print('='*70)
    print('ADDITIONAL FLOW TESTS')
    print('='*70)
    
    # =====================================================
    # SETUP: Create a complete working scenario
    # =====================================================
    print('\n[SETUP] Creating complete test scenario...')
    
    # Login as brand
    resp = requests.post(f'{base_url}/auth/login', data={'username': 'testbrand@demo.com', 'password': 'Test123!'})
    if resp.status_code != 200:
        print('[ERROR] Brand login failed')
        return
    brand_token = resp.json()['access_token']
    brand_headers = {'Authorization': f'Bearer {brand_token}'}
    print('  - Brand logged in')
    
    # Login as influencer
    resp = requests.post(f'{base_url}/auth/login', data={'username': 'testinfluencer@demo.com', 'password': 'Test123!'})
    if resp.status_code != 200:
        print('[ERROR] Influencer login failed')
        return
    influencer_token = resp.json()['access_token']
    influencer_headers = {'Authorization': f'Bearer {influencer_token}'}
    print('  - Influencer logged in')
    
    # Create campaign
    campaign_data = {
        'title': 'Advanced Flow Test Campaign',
        'description': 'Testing content submission, verification and payment release flows',
        'category': 'tech',
        'budget': 12000
    }
    resp = requests.post(f'{base_url}/campaigns', json=campaign_data, headers=brand_headers)
    if resp.status_code not in [200, 201]:
        print(f'[ERROR] Campaign creation failed: {resp.text}')
        return
    campaign = resp.json()
    campaign_id = campaign['id']
    print(f'  - Campaign created: ID {campaign_id}')
    
    # Activate campaign
    resp = requests.put(f'{base_url}/campaigns/{campaign_id}', json={'status': 'active'}, headers=brand_headers)
    print('  - Campaign activated')
    
    # Influencer applies
    resp = requests.post(f'{base_url}/campaigns/{campaign_id}/apply', 
        json={'application_message': 'Testing advanced flow', 'proposed_price': 10000}, 
        headers=influencer_headers)
    if resp.status_code not in [200, 201]:
        print(f'[ERROR] Application failed: {resp.text}')
        return
    print('  - Influencer applied')
    
    # Get influencer ID
    resp = requests.get(f'{base_url}/campaigns/{campaign_id}/applicants', headers=brand_headers)
    influencer_id = resp.json()[0]['influencer_id']
    
    # Brand accepts
    resp = requests.put(f'{base_url}/campaigns/{campaign_id}/applicants/{influencer_id}/accept', headers=brand_headers)
    print('  - Brand accepted influencer')
    
    # Influencer confirms dates
    resp = requests.put(f'{base_url}/campaigns/{campaign_id}/accept', 
        json={'content_upload_start': '2025-12-28', 'content_upload_end': '2025-12-30'}, 
        headers=influencer_headers)
    print('  - Influencer confirmed dates')
    
    # Brand makes payment
    resp = requests.post(f'{base_url}/campaigns/{campaign_id}/influencer/{influencer_id}/pay', 
        json={'amount': 10000}, headers=brand_headers)
    if resp.status_code != 200:
        print(f'[ERROR] Payment failed: {resp.text}')
        return
    print('  - Brand made payment (escrow)')
    
    print('\n[SETUP COMPLETE] Ready to test additional flows\n')
    
    # =====================================================
    # TEST 1: Influencer submits proof of work (Form data)
    # =====================================================
    print('='*70)
    print('TEST 1: Influencer Submits Proof of Work')
    print('='*70)
    
    # Submit proof using Form data (not JSON)
    proof_form_data = {
        'platform': 'instagram',
        'post_url': 'https://instagram.com/p/test_post_123456',
        'caption': 'Amazing collaboration with @brand! #sponsored #ad',
        'posted_at': datetime.now().strftime('%Y-%m-%dT%H:%M:%S'),
        'views': '1500',
        'likes': '350',
        'comments': '45',
        'shares': '12'
    }
    
    resp = requests.post(f'{base_url}/campaigns/{campaign_id}/proof', 
        data=proof_form_data, headers=influencer_headers)  # Note: data= not json=
    print(f'  Proof Submission Status: {resp.status_code}')
    
    proof_id = None
    if resp.status_code in [200, 201]:
        proof = resp.json()
        proof_id = proof.get('id')
        print(f'  [OK] Proof submitted successfully!')
        print(f'       Proof ID: {proof_id}')
        print(f'       Platform: {proof.get("platform")}')
        print(f'       Post URL: {proof.get("post_url")}')
        print(f'       Status: {proof.get("status")}')
    else:
        print(f'  [FAIL] Response: {resp.text[:300]}')
    
    # =====================================================
    # TEST 2: View submitted proofs
    # =====================================================
    print('\n' + '='*70)
    print('TEST 2: View Submitted Proofs')
    print('='*70)
    
    # Brand views proofs
    resp = requests.get(f'{base_url}/campaigns/{campaign_id}/proofs', headers=brand_headers)
    print(f'  Brand View Proofs Status: {resp.status_code}')
    
    if resp.status_code == 200:
        proofs = resp.json()
        print(f'  [OK] Found {len(proofs)} proof(s)')
        for p in proofs:
            print(f'       - ID: {p.get("id")}, Platform: {p.get("platform")}, Status: {p.get("status")}')
            if not proof_id:
                proof_id = p.get('id')
    else:
        print(f'  Response: {resp.text[:200]}')
    
    # =====================================================
    # TEST 3: Brand verifies proof
    # =====================================================
    print('\n' + '='*70)
    print('TEST 3: Brand Verifies Proof')
    print('='*70)
    
    if proof_id:
        # Endpoint is: PUT /proofs/{proof_id}/verify
        resp = requests.put(f'{base_url}/proofs/{proof_id}/verify', headers=brand_headers)
        print(f'  Proof Verification Status: {resp.status_code}')
        
        if resp.status_code == 200:
            result = resp.json()
            print(f'  [OK] {result.get("message")}')
        else:
            print(f'  Response: {resp.text[:200]}')
    else:
        print('  [SKIP] No proof ID available')
    
    # =====================================================
    # TEST 4: Payment Release
    # =====================================================
    print('\n' + '='*70)
    print('TEST 4: Brand Releases Payment')
    print('='*70)
    
    resp = requests.post(f'{base_url}/campaigns/{campaign_id}/influencer/{influencer_id}/release-payment', 
        headers=brand_headers)
    print(f'  Payment Release Status: {resp.status_code}')
    
    if resp.status_code == 200:
        result = resp.json()
        print(f'  [OK] {result.get("message")}')
    else:
        print(f'  Response: {resp.text[:300]}')
    
    # =====================================================
    # TEST 5: Check Final Campaign Status
    # =====================================================
    print('\n' + '='*70)
    print('TEST 5: Verify Final Status')
    print('='*70)
    
    # Check influencer's campaign status
    resp = requests.get(f'{base_url}/my-campaigns', headers=influencer_headers)
    if resp.status_code == 200:
        for ic in resp.json():
            if ic['campaign_id'] == campaign_id:
                print(f'  Influencer Campaign Status: {ic.get("status")}')
                print(f'  Payment Status: {ic.get("payment_status")}')
                print(f'  Completed At: {ic.get("completed_at")}')
    
    # =====================================================
    # TEST 6: Dashboard Stats
    # =====================================================
    print('\n' + '='*70)
    print('TEST 6: Dashboard Stats')
    print('='*70)
    
    # Brand dashboard stats
    resp = requests.get(f'{base_url}/dashboard/stats', headers=brand_headers)
    print(f'  Brand Dashboard Stats Status: {resp.status_code}')
    if resp.status_code == 200:
        stats = resp.json()
        print(f'  [OK] Brand Stats:')
        print(f'       - Total Campaigns: {stats.get("total_campaigns")}')
        print(f'       - Active Campaigns: {stats.get("active_campaigns")}')
        print(f'       - Completed Campaigns: {stats.get("completed_campaigns")}')
        print(f'       - Total Spent: {stats.get("total_spent")}')
    else:
        print(f'  Response: {resp.text[:200]}')
    
    # =====================================================
    # TEST 7: Campaign Analytics
    # =====================================================
    print('\n' + '='*70)
    print('TEST 7: Campaign Analytics')
    print('='*70)
    
    resp = requests.get(f'{base_url}/campaigns/{campaign_id}/analytics', headers=brand_headers)
    print(f'  Analytics Status: {resp.status_code}')
    if resp.status_code == 200:
        analytics = resp.json()
        print(f'  [OK] Campaign Analytics:')
        print(f'       - Total Applicants: {analytics.get("total_applicants")}')
        print(f'       - Accepted Influencers: {analytics.get("accepted_influencers")}')
        print(f'       - Completed Influencers: {analytics.get("completed_influencers")}')
        print(f'       - Total Views: {analytics.get("total_views")}')
        print(f'       - Total Likes: {analytics.get("total_likes")}')
        print(f'       - Total Comments: {analytics.get("total_comments")}')
    else:
        print(f'  Response: {resp.text[:200]}')
    
    # =====================================================
    # TEST 8: Escrow Endpoints
    # =====================================================
    print('\n' + '='*70)
    print('TEST 8: Escrow System')
    print('='*70)
    
    resp = requests.get(f'{base_url}/escrow/campaign/{campaign_id}', headers=brand_headers)
    print(f'  Escrow Status: {resp.status_code}')
    if resp.status_code == 200:
        escrow = resp.json()
        print(f'  [OK] Escrow Info:')
        for key, value in list(escrow.items())[:5]:
            print(f'       - {key}: {value}')
    else:
        print(f'  Response: {resp.text[:200]}')
    
    # =====================================================
    # TEST 9: Influencer Search
    # =====================================================
    print('\n' + '='*70)
    print('TEST 9: Influencer Search API')
    print('='*70)
    
    resp = requests.get(f'{base_url}/influencers', headers=brand_headers)
    print(f'  Influencer List Status: {resp.status_code}')
    if resp.status_code == 200:
        data = resp.json()
        influencers = data.get('influencers', []) if isinstance(data, dict) else data
        print(f'  [OK] Found {len(influencers)} influencer(s)')
    else:
        print(f'  Response: {resp.text[:200]}')
    
    # AI Smart Match
    resp = requests.get(f'{base_url}/influencers/smart-match/{campaign_id}', headers=brand_headers)
    print(f'  AI Smart Match Status: {resp.status_code}')
    if resp.status_code == 200:
        matches = resp.json()
        print(f'  [OK] Found {len(matches)} AI matches')
    else:
        print(f'  Response: {resp.text[:200]}')
    
    # =====================================================
    # SUMMARY
    # =====================================================
    print('\n' + '='*70)
    print('ADDITIONAL FLOW TESTS COMPLETE')
    print('='*70)
    print(f'Campaign ID tested: {campaign_id}')
    print(f'Influencer ID: {influencer_id}')
    print(f'Proof ID: {proof_id}')
    print('='*70)

if __name__ == '__main__':
    test_additional_flows()
