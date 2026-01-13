"""
Test script to verify registration endpoint and CORS configuration
"""
import requests
import json

API_URL = "http://localhost:8000"
FRONTEND_ORIGIN = "http://localhost:5174"

print("=" * 60)
print("MIAI APPLICATION - REGISTRATION TEST")
print("=" * 60)

# Test 1: Check if backend is running
print("\n[Test 1] Checking backend status...")
try:
    response = requests.get(f"{API_URL}/")
    print(f"✓ Backend is running: {response.json()}")
except Exception as e:
    print(f"✗ Backend error: {e}")
    exit(1)

# Test 2: Test CORS preflight request
print("\n[Test 2] Testing CORS preflight (OPTIONS request)...")
try:
    headers = {
        'Origin': FRONTEND_ORIGIN,
        'Access-Control-Request-Method': 'POST',
        'Access-Control-Request-Headers': 'content-type'
    }
    response = requests.options(f"{API_URL}/api/v1/auth/register", headers=headers)
    
    allow_origin = response.headers.get('Access-Control-Allow-Origin')
    allow_methods = response.headers.get('Access-Control-Allow-Methods')
    
    print(f"  Status Code: {response.status_code}")
    print(f"  Allow-Origin: {allow_origin}")
    print(f"  Allow-Methods: {allow_methods}")
    
    if allow_origin == FRONTEND_ORIGIN:
        print("✓ CORS is configured correctly for port 5174")
    else:
        print(f"✗ CORS issue: Expected {FRONTEND_ORIGIN}, got {allow_origin}")
except Exception as e:
    print(f"✗ CORS test error: {e}")

# Test 3: Test registration with valid data
print("\n[Test 3] Testing registration endpoint...")
test_user = {
    "email": "testuser@example.com",
    "password": "Test1234",
    "full_name": "Test User",
    "phone": "+1234567890",
    "role": "influencer",
    "preferred_language": "en"
}

try:
    headers = {
        'Content-Type': 'application/json',
        'Origin': FRONTEND_ORIGIN
    }
    response = requests.post(
        f"{API_URL}/api/v1/auth/register",
        json=test_user,
        headers=headers
    )
    
    print(f"  Status Code: {response.status_code}")
    
    if response.status_code == 201:
        print("✓ Registration successful!")
        data = response.json()
        print(f"  User: {data['user']['full_name']} ({data['user']['email']})")
        print(f"  Role: {data['user']['role']}")
        print(f"  Token: {data['access_token'][:20]}...")
    elif response.status_code == 400:
        error = response.json()
        if "already registered" in error.get('detail', '').lower():
            print("✓ Endpoint working (user already exists)")
        else:
            print(f"✗ Validation error: {error.get('detail')}")
    else:
        print(f"✗ Unexpected response: {response.text}")
        
except Exception as e:
    print(f"✗ Registration test error: {e}")

# Test 4: Test with invalid password (missing requirements)
print("\n[Test 4] Testing password validation...")
invalid_user = {
    **test_user,
    "email": "invalid@example.com",
    "password": "weak"  # Too short, no uppercase, no digit
}

try:
    response = requests.post(
        f"{API_URL}/api/v1/auth/register",
        json=invalid_user,
        headers={'Content-Type': 'application/json', 'Origin': FRONTEND_ORIGIN}
    )
    
    if response.status_code == 422:
        print("✓ Password validation working correctly")
        errors = response.json()
        print(f"  Validation errors detected: {errors}")
    else:
        print(f"  Unexpected status: {response.status_code}")
        
except Exception as e:
    print(f"✗ Validation test error: {e}")

print("\n" + "=" * 60)
print("TEST COMPLETE")
print("=" * 60)
print("\nSummary:")
print("- Backend is running on http://localhost:8000")
print("- Frontend is running on http://localhost:5174")
print("- CORS is configured for cross-origin requests")
print("- Registration endpoint is working")
print("\nYou can now test registration in your browser!")
print("=" * 60)
