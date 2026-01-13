import requests

def get_token(email, password):
    url = "http://localhost:8000/api/v1/auth/login"
    data = {"username": email, "password": password}
    response = requests.post(url, data=data)
    if response.status_code == 200:
        return response.json()["access_token"]
    else:
        raise Exception(f"Login failed: {response.text}")

if __name__ == "__main__":
    try:
        token = get_token("deepak@gmail.com", "password123")
        print(token)
    except Exception as e:
        print(e)
