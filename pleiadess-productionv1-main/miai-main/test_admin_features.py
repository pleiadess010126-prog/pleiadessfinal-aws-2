"""
Admin Features Test:
1. Admin Login/Creation
2. User Management (list, activate, deactivate)
3. KYC Management (view, verify, reject)
4. Platform Statistics
"""
import requests
import json

base_url = 'http://localhost:8000/api/v1'

# Open output file
out = open('admin_test_results.txt', 'w', encoding='utf-8')

def log(msg):
    print(msg)
    out.write(msg + '\n')
    out.flush()

log('='*70)
log('ADMIN FEATURES TEST')
log('='*70)

# =====================================================
# STEP 1: TRY ADMIN LOGIN OR CREATE ADMIN
# =====================================================
log('')
log('='*70)
log('STEP 1: ADMIN LOGIN')
log('='*70)

# Try logging in as admin
admin_email = 'admin@pleidess.com'
admin_password = 'Admin123!'

resp = requests.post(f'{base_url}/auth/login', data={'username': admin_email, 'password': admin_password})
log(f'1a. Admin Login: {resp.status_code}')

if resp.status_code != 200:
    log('    Admin does not exist, trying to create one...')
    
    # Register admin (need to check if role can be set to admin)
    register_data = {
        'email': admin_email,
        'password': admin_password,
        'full_name': 'Platform Admin',
        'role': 'admin'
    }
    resp = requests.post(f'{base_url}/auth/register', json=register_data)
    log(f'1b. Admin Registration: {resp.status_code}')
    
    if resp.status_code in [200, 201]:
        log('    Admin created successfully')
        # Now login
        resp = requests.post(f'{base_url}/auth/login', data={'username': admin_email, 'password': admin_password})
        log(f'1c. Admin Login after registration: {resp.status_code}')
    else:
        log(f'    Registration failed: {resp.text[:200]}')
        # Try default admin
        resp = requests.post(f'{base_url}/auth/login', data={'username': 'admin@example.com', 'password': 'admin123'})
        log(f'1d. Try default admin: {resp.status_code}')

if resp.status_code == 200:
    admin_token = resp.json()['access_token']
    admin_headers = {'Authorization': f'Bearer {admin_token}'}
    log('    Admin logged in successfully!')
else:
    log('    [ERROR] Could not login as admin. Testing with available account...')
    # Try to promote a user to admin via database or proceed with what we have
    admin_token = None
    admin_headers = {}

# =====================================================
# STEP 2: PLATFORM STATISTICS
# =====================================================
log('')
log('='*70)
log('STEP 2: PLATFORM STATISTICS')
log('='*70)

if admin_token:
    resp = requests.get(f'{base_url}/admin/stats/overview', headers=admin_headers)
    log(f'2a. Platform Stats: {resp.status_code}')
    if resp.status_code == 200:
        stats = resp.json()
        log('    User Statistics:')
        log(f'      - Total Users: {stats["users"]["total"]}')
        log(f'      - Influencers: {stats["users"]["influencers"]}')
        log(f'      - Advertisers: {stats["users"]["advertisers"]}')
        log(f'      - Admins: {stats["users"]["admins"]}')
        log('    KYC Statistics:')
        log(f'      - Total Documents: {stats["kyc"]["total"]}')
        log(f'      - Pending: {stats["kyc"]["pending"]}')
        log(f'      - Verified: {stats["kyc"]["verified"]}')
        log(f'      - Rejected: {stats["kyc"]["rejected"]}')
    else:
        log(f'    Response: {resp.text[:200]}')
else:
    log('    [SKIP] No admin token')

# =====================================================
# STEP 3: USER MANAGEMENT
# =====================================================
log('')
log('='*70)
log('STEP 3: USER MANAGEMENT')
log('='*70)

if admin_token:
    # List all users
    resp = requests.get(f'{base_url}/admin/users', headers=admin_headers)
    log(f'3a. List All Users: {resp.status_code}')
    if resp.status_code == 200:
        users = resp.json()
        log(f'    Found {len(users)} users')
        for user in users[:5]:
            log(f'      - ID: {user["id"]}, Email: {user["email"]}, Role: {user["role"]}, Active: {user["is_active"]}')
        
        # Get a non-admin user to test activation/deactivation
        test_user = next((u for u in users if u['role'] != 'admin'), None)
        if test_user:
            test_user_id = test_user['id']
            log(f'\n    Testing with user ID: {test_user_id} ({test_user["email"]})')
            
            # Deactivate user
            resp = requests.put(f'{base_url}/admin/users/{test_user_id}/deactivate', headers=admin_headers)
            log(f'3b. Deactivate User: {resp.status_code}')
            if resp.status_code == 200:
                log(f'    Result: {resp.json().get("message")}')
            
            # Reactivate user
            resp = requests.put(f'{base_url}/admin/users/{test_user_id}/activate', headers=admin_headers)
            log(f'3c. Activate User: {resp.status_code}')
            if resp.status_code == 200:
                log(f'    Result: {resp.json().get("message")}')
    else:
        log(f'    Response: {resp.text[:200]}')
    
    # Filter by role
    resp = requests.get(f'{base_url}/admin/users?role=influencer', headers=admin_headers)
    log(f'3d. List Influencers Only: {resp.status_code}')
    if resp.status_code == 200:
        influencers = resp.json()
        log(f'    Found {len(influencers)} influencers')
    
    resp = requests.get(f'{base_url}/admin/users?role=advertiser', headers=admin_headers)
    log(f'3e. List Advertisers Only: {resp.status_code}')
    if resp.status_code == 200:
        advertisers = resp.json()
        log(f'    Found {len(advertisers)} advertisers')
else:
    log('    [SKIP] No admin token')

# =====================================================
# STEP 4: KYC MANAGEMENT
# =====================================================
log('')
log('='*70)
log('STEP 4: KYC MANAGEMENT')
log('='*70)

if admin_token:
    # List all KYC documents
    resp = requests.get(f'{base_url}/admin/kyc/documents', headers=admin_headers)
    log(f'4a. List All KYC Documents: {resp.status_code}')
    if resp.status_code == 200:
        docs = resp.json()
        log(f'    Found {len(docs)} KYC documents')
        for doc in docs[:3]:
            log(f'      - ID: {doc["id"]}, Type: {doc["document_type"]}, Status: {doc["status"]}')
    else:
        log(f'    Response: {resp.text[:200]}')
    
    # Get pending count
    resp = requests.get(f'{base_url}/admin/kyc/documents/pending/count', headers=admin_headers)
    log(f'4b. Pending KYC Count: {resp.status_code}')
    if resp.status_code == 200:
        count = resp.json()
        log(f'    Pending: {count.get("pending_count")}')
    
    # Filter by status
    resp = requests.get(f'{base_url}/admin/kyc/documents?status_filter=pending', headers=admin_headers)
    log(f'4c. Filter Pending Documents: {resp.status_code}')
    if resp.status_code == 200:
        pending = resp.json()
        log(f'    Found {len(pending)} pending documents')
        
        # If there's a pending document, test verify/reject
        if pending:
            test_doc_id = pending[0]['id']
            log(f'\n    Testing with document ID: {test_doc_id}')
            
            # Mark as under review
            resp = requests.put(f'{base_url}/admin/kyc/documents/{test_doc_id}/review', headers=admin_headers)
            log(f'4d. Mark Under Review: {resp.status_code}')
            if resp.status_code == 200:
                log(f'    Result: {resp.json().get("message")}')
            
            # Verify document
            resp = requests.put(f'{base_url}/admin/kyc/documents/{test_doc_id}/verify', headers=admin_headers)
            log(f'4e. Verify Document: {resp.status_code}')
            if resp.status_code == 200:
                log(f'    Result: {resp.json().get("message")}')
            else:
                log(f'    Response: {resp.text[:150]}')
else:
    log('    [SKIP] No admin token')

# =====================================================
# STEP 5: DISPUTE/ESCROW MANAGEMENT (Check if exists)
# =====================================================
log('')
log('='*70)
log('STEP 5: ESCROW/DISPUTE MANAGEMENT')
log('='*70)

if admin_token:
    # Check if there are any escrow endpoints for admin
    resp = requests.get(f'{base_url}/escrow/pending', headers=admin_headers)
    log(f'5a. Check Pending Escrow: {resp.status_code}')
    if resp.status_code == 200:
        escrow = resp.json()
        log(f'    Pending escrow items: {len(escrow) if isinstance(escrow, list) else escrow}')
    else:
        log(f'    Response: {resp.text[:150]}')
else:
    log('    [SKIP] No admin token')

# =====================================================
# SUMMARY
# =====================================================
log('')
log('='*70)
log('ADMIN FEATURES TEST COMPLETE')
log('='*70)
log('Tests Completed:')
log('  1. Admin Login')
log('  2. Platform Statistics')
log('  3. User Management (list, activate, deactivate)')
log('  4. KYC Management (list, filter, verify)')
log('  5. Escrow/Dispute Management')
log('='*70)

out.close()
print('Results saved to admin_test_results.txt')
