"""
Complete Advanced Feature Tests with Setup:
1. Profile Creation
2. Influencer Search  
3. AI Smart Match
4. KYC Flow
5. Brand Invites Influencer
"""
import requests
import json

base_url = 'http://localhost:8000/api/v1'

# Open output file
out = open('advanced_flow_results.txt', 'w', encoding='utf-8')

def log(msg):
    print(msg)
    out.write(msg + '\n')
    out.flush()

# Login as brand
resp = requests.post(f'{base_url}/auth/login', data={'username': 'testbrand@demo.com', 'password': 'Test123!'})
brand_token = resp.json()['access_token']
brand_headers = {'Authorization': f'Bearer {brand_token}'}

# Login as influencer
resp = requests.post(f'{base_url}/auth/login', data={'username': 'testinfluencer@demo.com', 'password': 'Test123!'})
influencer_token = resp.json()['access_token']
influencer_headers = {'Authorization': f'Bearer {influencer_token}'}

log('='*70)
log('ADVANCED FEATURE TESTS')
log('='*70)

# =====================================================
# SETUP: CREATE INFLUENCER PROFILE
# =====================================================
log('')
log('='*70)
log('SETUP: CREATE INFLUENCER PROFILE')
log('='*70)

profile_data = {
    'bio': 'Fashion and lifestyle influencer passionate about sustainable fashion',
    'specialization': 'fashion',
    'niches': ['sustainable', 'lifestyle', 'beauty'],
    'city': 'Mumbai',
    'state': 'Maharashtra',
    'country': 'India',
    'instagram_handle': '@testinfluencer',
    'instagram_followers': 50000,
    'instagram_engagement_rate': 5.2,
    'instagram_verified': False,
    'youtube_handle': '@testinfluencer',
    'youtube_subscribers': 10000,
    'youtube_engagement_rate': 4.0,
    'youtube_verified': False,
    'tiktok_handle': '@testinfluencer',
    'tiktok_followers': 25000,
    'tiktok_engagement_rate': 8.5,
    'price_per_post_instagram': 5000,
    'price_per_video_youtube': 15000,
    'price_per_video_tiktok': 3000,
    'audience_gender_male': 35.0,
    'audience_gender_female': 65.0,
    'audience_age_18_24': 45.0,
    'audience_age_25_34': 35.0,
    'audience_age_35_plus': 20.0,
}

resp = requests.post(f'{base_url}/influencers/profile', json=profile_data, headers=influencer_headers)
log(f'Profile Creation: {resp.status_code}')
if resp.status_code in [200, 201]:
    profile = resp.json()
    log(f'    Profile ID: {profile.get("id")}')
    log(f'    Created for user: {profile.get("user_id")}')
else:
    log(f'    Response: {resp.text[:200]}')

# =====================================================
# TEST 1: INFLUENCER SEARCH
# =====================================================
log('')
log('='*70)
log('TEST 1: INFLUENCER SEARCH')
log('='*70)

# Search all
resp = requests.get(f'{base_url}/influencers/search', headers=brand_headers)
log(f'1a. Search All Influencers: {resp.status_code}')
if resp.status_code == 200:
    influencers = resp.json()
    log(f'    Found {len(influencers)} influencer(s)')
    for inf in influencers[:3]:
        log(f'    - ID: {inf.get("id")}, Name: {inf.get("full_name")}, IG: {inf.get("instagram_followers")}')

# Search by specialization
resp = requests.get(f'{base_url}/influencers/search?specialization=fashion', headers=brand_headers)
log(f'1b. Search Fashion Influencers: {resp.status_code}')
if resp.status_code == 200:
    influencers = resp.json()
    log(f'    Found {len(influencers)} fashion influencer(s)')

# Search with minimum followers
resp = requests.get(f'{base_url}/influencers/search?min_followers=10000', headers=brand_headers)
log(f'1c. Search 10K+ Followers: {resp.status_code}')
if resp.status_code == 200:
    influencers = resp.json()
    log(f'    Found {len(influencers)} influencer(s) with 10K+ followers')

# Get profile by user ID
resp = requests.get(f'{base_url}/influencers/7', headers=brand_headers)
log(f'1d. Get Profile (User ID 7): {resp.status_code}')
if resp.status_code == 200:
    inf = resp.json()
    log(f'    Name: {inf.get("full_name")}')
    log(f'    Instagram: {inf.get("instagram_followers")} followers')

# =====================================================
# TEST 2: AI RECOMMENDATIONS
# =====================================================
log('')
log('='*70)
log('TEST 2: AI RECOMMENDATIONS')
log('='*70)

# Get AI options
resp = requests.get(f'{base_url}/influencers/ai/options', headers=brand_headers)
log(f'2a. Get AI Options: {resp.status_code}')
if resp.status_code == 200:
    options = resp.json()
    industries = options.get('industries', [])[:5]
    log(f'    Industries: {industries}')
    log(f'    Budget Options: {options.get("budget_options", [])[:3]}')

# AI Recommendations
ai_request = {
    'industry': 'Fashion & Style',
    'description': 'Looking for fashion influencers for our summer collection launch. Need creators who specialize in sustainable fashion and lifestyle content.',
    'budget_range': '10k-50k',
    'audience_size': '10k-100k'
}
resp = requests.post(f'{base_url}/influencers/ai/recommend', json=ai_request, headers=brand_headers)
log(f'2b. AI Recommendations: {resp.status_code}')
if resp.status_code == 200:
    result = resp.json()
    recs = result.get('recommendations', [])
    log(f'    Total Analyzed: {result.get("total_analyzed")}')
    log(f'    Recommendations: {len(recs)}')
    for r in recs[:3]:
        log(f'    - Score: {r.get("match_score")}, Name: {r.get("full_name")}, IG: {r.get("instagram_followers")}')
        log(f'      Reasons: {r.get("match_reasons", [])[:2]}')
else:
    log(f'    Response: {resp.text[:300]}')

# =====================================================
# TEST 3: KYC FLOW
# =====================================================
log('')
log('='*70)
log('TEST 3: KYC FLOW')
log('='*70)

# Document status
resp = requests.get(f'{base_url}/kyc/documents/status', headers=influencer_headers)
log(f'3a. KYC Document Status: {resp.status_code}')
if resp.status_code == 200:
    status = resp.json()
    log(f'    Is Verified: {status.get("is_verified")}')
    log(f'    Is Complete: {status.get("is_complete")}')

# Get documents
resp = requests.get(f'{base_url}/kyc/documents', headers=influencer_headers)
log(f'3b. Get Documents: {resp.status_code}')
if resp.status_code == 200:
    docs = resp.json()
    log(f'    Documents: {len(docs)}')

# Get social accounts
resp = requests.get(f'{base_url}/kyc/social-accounts', headers=influencer_headers)
log(f'3c. Get Social Accounts: {resp.status_code}')
if resp.status_code == 200:
    accounts = resp.json()
    log(f'    Social Accounts: {len(accounts)}')
    for acc in accounts:
        log(f'    - {acc.get("platform")}: {acc.get("handle")}')

# Add social account
social_data = {
    'platform': 'youtube',
    'handle': '@testinfluencer_yt',
    'followers': 10000,
    'url': 'https://youtube.com/@testinfluencer_yt'
}
resp = requests.post(f'{base_url}/kyc/social-accounts', json=social_data, headers=influencer_headers)
log(f'3d. Add Social Account: {resp.status_code}')
if resp.status_code in [200, 201]:
    log('    YouTube account added!')
else:
    log(f'    Response: {resp.text[:150]}')

# Profile completeness
resp = requests.get(f'{base_url}/kyc/profile/completeness', headers=influencer_headers)
log(f'3e. Profile Completeness: {resp.status_code}')
if resp.status_code == 200:
    score = resp.json()
    log(f'    Score: {score.get("score")}%')

# =====================================================
# TEST 4: BRAND INVITES INFLUENCER
# =====================================================
log('')
log('='*70)
log('TEST 4: BRAND INVITES INFLUENCER TO CAMPAIGN')
log('='*70)

# Create campaign
campaign_data = {
    'title': 'Direct Invite Test Campaign',
    'description': 'Brand directly inviting an influencer for collaboration',
    'category': 'fashion',
    'budget': 25000
}
resp = requests.post(f'{base_url}/campaigns', json=campaign_data, headers=brand_headers)
if resp.status_code in [200, 201]:
    campaign = resp.json()
    campaign_id = campaign['id']
    log(f'4a. Created Campaign: ID {campaign_id}')
    
    # Search for influencer to invite
    resp = requests.get(f'{base_url}/influencers/search', headers=brand_headers)
    if resp.status_code == 200:
        influencers = resp.json()
        if influencers:
            target_influencer = influencers[0]
            target_id = target_influencer['user_id']
            log(f'4b. Selected Influencer: {target_influencer.get("full_name")} (User ID: {target_id})')
            
            # Invite influencer
            resp = requests.post(f'{base_url}/campaigns/{campaign_id}/invite/{target_id}', headers=brand_headers)
            log(f'4c. Send Invitation: {resp.status_code}')
            if resp.status_code == 200:
                result = resp.json()
                log(f'    Result: {result.get("message")}')
                log(f'    Status: {result.get("status")}')
            else:
                log(f'    Response: {resp.text[:200]}')
            
            # Check influencer's invitations
            resp = requests.get(f'{base_url}/my-campaigns', headers=influencer_headers)
            log(f'4d. Influencer Campaigns: {resp.status_code}')
            if resp.status_code == 200:
                campaigns = resp.json()
                log(f'    Total campaigns: {len(campaigns)}')
                for c in campaigns:
                    if c['campaign_id'] == campaign_id:
                        log(f'    >> Found invitation! Status: {c.get("status")}')
                        
                        # Accept invitation
                        accept_data = {
                            'content_upload_start': '2025-12-30',
                            'content_upload_end': '2025-12-31'
                        }
                        resp = requests.put(f'{base_url}/campaigns/{campaign_id}/accept', 
                            json=accept_data, headers=influencer_headers)
                        log(f'4e. Accept Invitation: {resp.status_code}')
                        if resp.status_code == 200:
                            result = resp.json()
                            log(f'    Result: {result.get("message")}')
                            log(f'    Agreed Price: {result.get("agreed_price")}')
                        break
        else:
            log('    No influencers found to invite')
else:
    log(f'    Campaign creation failed: {resp.text[:200]}')

# =====================================================
# TEST 5: MY PROFILE & SUGGESTED PRICES
# =====================================================
log('')
log('='*70)
log('TEST 5: PROFILE MANAGEMENT')  
log('='*70)

# Get my profile
resp = requests.get(f'{base_url}/influencers/profile/me', headers=influencer_headers)
log(f'5a. Get My Profile: {resp.status_code}')
if resp.status_code == 200:
    profile = resp.json()
    log(f'    Bio: {str(profile.get("bio"))[:50]}...')
    log(f'    Instagram: {profile.get("instagram_followers")} followers')
    log(f'    YouTube: {profile.get("youtube_subscribers")} subscribers')

# Get suggested prices
resp = requests.get(f'{base_url}/influencers/profile/me/suggested-prices', headers=influencer_headers)
log(f'5b. Suggested Prices: {resp.status_code}')
if resp.status_code == 200:
    prices = resp.json()
    log(f'    Instagram Post: Rs. {prices.get("instagram_post", 0)}')
    log(f'    YouTube Video: Rs. {prices.get("youtube_video", 0)}')
    log(f'    TikTok Video: Rs. {prices.get("tiktok_video", 0)}')

# =====================================================
# SUMMARY
# =====================================================
log('')
log('='*70)
log('TEST SUMMARY')
log('='*70)
log('  SETUP: Influencer Profile Creation')
log('  TEST 1: Influencer Search - with filters')
log('  TEST 2: AI Recommendations - industry matching')
log('  TEST 3: KYC Flow - documents, social accounts')
log('  TEST 4: Brand Invitation - invite and accept')
log('  TEST 5: Profile Management - profile and pricing')
log('='*70)
log('ALL TESTS COMPLETE')
log('='*70)

out.close()
print('Results saved to advanced_flow_results.txt')
