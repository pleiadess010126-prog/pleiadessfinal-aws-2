"""
End-to-End Flow Test (ASCII version)
"""

import requests
import json

base_url = 'http://localhost:8000/api/v1'

def test_e2e_flow():
    print('='*60)
    print('END-TO-END FLOW TEST')
    print('='*60)

    # Step 1: Login as Brand
    print('\nStep 1: Logging in as Brand...')
    brand_login = {'username': 'testbrand@demo.com', 'password': 'Test123!'}
    resp = requests.post(f'{base_url}/auth/login', data=brand_login)
    print(f'Status: {resp.status_code}')

    if resp.status_code == 200:
        brand_token = resp.json()['access_token']
        print('[OK] Got brand token')
    else:
        print(f'[FAIL]: {resp.text}')
        return

    brand_headers = {'Authorization': f'Bearer {brand_token}'}

    # Step 2: Create a Campaign
    print('\nStep 2: Creating campaign as Brand...')
    campaign_data = {
        'title': 'E2E Test Campaign - Fashion Partnership',
        'description': 'Looking for fashion influencers for our exciting summer collection launch campaign.',
        'category': 'fashion',
        'target_platforms': ['instagram', 'youtube'],
        'budget': 15000
    }
    resp = requests.post(f'{base_url}/campaigns', json=campaign_data, headers=brand_headers)
    print(f'Status: {resp.status_code}')

    if resp.status_code in [200, 201]:
        campaign = resp.json()
        campaign_id = campaign.get('id')
        print(f'[OK] Campaign ID: {campaign_id}')
        print(f'     Initial Status: {campaign.get("status")}')
    else:
        print(f'[FAIL]: {resp.text}')
        return

    # Step 2b: Update campaign to active status
    print('\nStep 2b: Setting campaign to ACTIVE...')
    update_data = {'status': 'active'}
    resp = requests.put(f'{base_url}/campaigns/{campaign_id}', json=update_data, headers=brand_headers)
    print(f'Status: {resp.status_code}')
    
    if resp.status_code == 200:
        updated_campaign = resp.json()
        print(f'[OK] Campaign status updated to: {updated_campaign.get("status")}')
    else:
        print(f'[WARN]: {resp.text[:200]}')
        # Try alternative - might already be active or different path

    # Step 3: Login as Influencer
    print('\nStep 3: Logging in as Influencer...')
    influencer_login = {'username': 'testinfluencer@demo.com', 'password': 'Test123!'}
    resp = requests.post(f'{base_url}/auth/login', data=influencer_login)
    print(f'Status: {resp.status_code}')

    if resp.status_code == 200:
        influencer_token = resp.json()['access_token']
        print('[OK] Got influencer token')
    else:
        print(f'[FAIL]: {resp.text}')
        return

    influencer_headers = {'Authorization': f'Bearer {influencer_token}'}

    # Step 4: Influencer browses campaigns
    print('\nStep 4: Influencer browsing campaigns...')
    resp = requests.get(f'{base_url}/campaigns?status=active', headers=influencer_headers)
    print(f'Status: {resp.status_code}')
    if resp.status_code == 200:
        data = resp.json()
        campaigns = data.get('campaigns', [])
        print(f'[OK] Found {len(campaigns)} active campaigns')
        for c in campaigns:
            print(f'     - ID {c.get("id")}: {c.get("title")} (Status: {c.get("status")})')

    # Step 5: Influencer applies to campaign
    print(f'\nStep 5: Influencer applying to campaign {campaign_id}...')
    application_data = {
        'application_message': 'I am a perfect fit for your fashion campaign! I have 50K followers with 5% engagement rate.',
        'proposed_content': 'I will create 2 Instagram posts and 1 YouTube short.',
        'proposed_price': 8000
    }
    resp = requests.post(f'{base_url}/campaigns/{campaign_id}/apply', json=application_data, headers=influencer_headers)
    print(f'Status: {resp.status_code}')

    application_id = None
    if resp.status_code in [200, 201]:
        application = resp.json()
        application_id = application.get('id')
        print(f'[OK] Application ID: {application_id}')
    else:
        print(f'[FAIL]: {resp.text[:200]}')

    # Step 6: Brand views applicants
    print(f'\nStep 6: Brand viewing applicants...')
    resp = requests.get(f'{base_url}/campaigns/{campaign_id}/applicants', headers=brand_headers)
    print(f'Status: {resp.status_code}')

    applicant_influencer_id = None
    if resp.status_code == 200:
        applicants = resp.json()
        print(f'[OK] Found {len(applicants)} applicants')
        for a in applicants:
            print(f'     - Influencer ID: {a.get("influencer_id")}, Status: {a.get("status")}')
            applicant_influencer_id = a.get('influencer_id')
    else:
        print(f'[FAIL]: {resp.text}')

    # Step 7: Brand accepts influencer
    if applicant_influencer_id:
        print(f'\nStep 7: Brand accepting influencer {applicant_influencer_id}...')
        resp = requests.put(
            f'{base_url}/campaigns/{campaign_id}/applicants/{applicant_influencer_id}/accept', 
            headers=brand_headers
        )
        print(f'Status: {resp.status_code}')
        if resp.status_code == 200:
            print('[OK] Influencer accepted!')
        else:
            print(f'[FAIL]: {resp.text[:200]}')

    # Step 8: Payment flow
    if applicant_influencer_id:
        print('\nStep 8a: Influencer confirming dates...')
        accept_data = {'content_upload_start': '2025-12-29', 'content_upload_end': '2025-12-30'}
        resp = requests.put(f'{base_url}/campaigns/{campaign_id}/accept', json=accept_data, headers=influencer_headers)
        print(f'Status: {resp.status_code}')
        if resp.status_code == 200:
            print('[OK] Dates confirmed')
        else:
            print(f'Response: {resp.text[:200]}')
        
        print('\nStep 8b: Brand making payment...')
        payment_data = {'amount': 8000, 'payment_method': 'razorpay'}
        resp = requests.post(
            f'{base_url}/campaigns/{campaign_id}/influencer/{applicant_influencer_id}/pay', 
            json=payment_data,
            headers=brand_headers
        )
        print(f'Status: {resp.status_code}')
        if resp.status_code in [200, 201]:
            print('[OK] Payment initiated!')
            print(f'Response: {resp.json()}')
        else:
            print(f'Response: {resp.text[:300]}')

    print('\n' + '='*60)
    print('SUMMARY')
    print('='*60)
    print(f'Campaign Created: ID {campaign_id}')
    print(f'Application Submitted: ID {application_id}')
    print(f'Influencer Accepted: ID {applicant_influencer_id}')
    print('='*60)
    print('END-TO-END FLOW TEST COMPLETE')
    print('='*60)

if __name__ == '__main__':
    test_e2e_flow()
