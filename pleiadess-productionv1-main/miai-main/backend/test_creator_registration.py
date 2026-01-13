"""
Test Creator Registration Flow
This script tests if creator registration works properly
"""
import requests
import json
from datetime import datetime

# API base URL
BASE_URL = "http://localhost:8000/api/v1"

# Generate unique email
timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
test_email = f"testcreator{timestamp}@example.com"

print("=" * 60)
print("Testing Creator Registration Flow")
print("=" * 60)

# Test data
registration_data = {
    "email": test_email,
    "password": "Test@12345",
    "full_name": "Test Creator User",
    "phone": "9876543210",
    "role": "influencer",
    "preferred_language": "en"
}

print(f"\n1. Attempting to register creator...")
print(f"   Email: {test_email}")
print(f"   Role: influencer")

try:
    # Register user
    response = requests.post(
        f"{BASE_URL}/auth/register",
        json=registration_data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"\n2. Response Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Registration successful!")
        print(f"\n3. Response data:")
        print(f"   - Access Token: {data.get('access_token', 'N/A')[:50]}...")
        print(f"   - User ID: {data.get('user', {}).get('id')}")
        print(f"   - User Email: {data.get('user', {}).get('email')}")
        print(f"   - User Role: {data.get('user', {}).get('role')}")
        print(f"   - User Name: {data.get('user', {}).get('full_name')}")
        print(f"   - Is Verified: {data.get('user', {}).get('is_verified')}")
        
        # Test accessing dashboard with token
        token = data.get('access_token')
        if token:
            print(f"\n4. Testing dashboard access...")
            headers = {"Authorization": f"Bearer {token}"}
            
            # Get current user
            user_response = requests.get(
                f"{BASE_URL}/users/me",
                headers=headers
            )
            
            if user_response.status_code == 200:
                user_data = user_response.json()
                print(f"✅ Dashboard access successful!")
                print(f"   - User can access their data")
                print(f"   - Role: {user_data.get('role')}")
            else:
                print(f"❌ Dashboard access failed: {user_response.status_code}")
                print(f"   Response: {user_response.text}")
        
        print(f"\n" + "=" * 60)
        print(f"✅ CREATOR REGISTRATION FLOW: SUCCESS")
        print(f"=" * 60)
        
    else:
        print(f"❌ Registration failed!")
        print(f"\n3. Error response:")
        try:
            error_data = response.json()
            print(f"   {json.dumps(error_data, indent=2)}")
        except:
            print(f"   {response.text}")
        
        print(f"\n" + "=" * 60)
        print(f"❌ CREATOR REGISTRATION FLOW: FAILED")
        print(f"=" * 60)

except requests.exceptions.ConnectionError:
    print(f"❌ Connection Error: Cannot connect to backend at {BASE_URL}")
    print(f"   Make sure the backend server is running on port 8000")
except Exception as e:
    print(f"❌ Error: {str(e)}")

print(f"\nTest completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
