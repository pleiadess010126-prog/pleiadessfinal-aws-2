import requests

print("Testing via proxy 5173...")
r = requests.post(
    "http://localhost:5173/api/v1/auth/login/json", 
    json={"email": "brand@antigravity.com", "password": "BrandPassword123!"}
)
print(f"Status: {r.status_code}")
print(f"Response: {r.text[:200] if r.text else 'Empty'}")

print("\nTesting via proxy 5174...")
r = requests.post(
    "http://localhost:5174/api/v1/auth/login/json", 
    json={"email": "brand@antigravity.com", "password": "BrandPassword123!"}
)
print(f"Status: {r.status_code}")
print(f"Response: {r.text[:200] if r.text else 'Empty'}")
