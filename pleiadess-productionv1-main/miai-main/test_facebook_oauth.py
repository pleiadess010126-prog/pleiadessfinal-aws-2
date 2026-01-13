"""
Test Facebook OAuth Credentials
Validates that the Facebook App ID and Secret are working correctly
"""

import requests
import sys

# Facebook credentials to test
FACEBOOK_CLIENT_ID = "1576993190172639"
FACEBOOK_CLIENT_SECRET = "2776c8244ce4ed5da4183c9c0f53c294"

def test_facebook_credentials():
    """Test Facebook OAuth credentials by requesting an app access token"""
    print("=" * 60)
    print("Testing Facebook OAuth Credentials")
    print("=" * 60)
    print(f"\nClient ID: {FACEBOOK_CLIENT_ID}")
    print(f"Client Secret: {FACEBOOK_CLIENT_SECRET[:8]}...{FACEBOOK_CLIENT_SECRET[-4:]}")
    print()
    
    # Facebook's endpoint to get an app access token
    # This is the simplest way to validate credentials
    token_url = "https://graph.facebook.com/oauth/access_token"
    
    params = {
        "client_id": FACEBOOK_CLIENT_ID,
        "client_secret": FACEBOOK_CLIENT_SECRET,
        "grant_type": "client_credentials"
    }
    
    try:
        print("[*] Requesting app access token from Facebook...")
        response = requests.get(token_url, params=params, timeout=10)
        
        print(f"[*] Response Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            if "access_token" in data:
                print("\n" + "=" * 60)
                print("[SUCCESS] Facebook credentials are VALID!")
                print("=" * 60)
                print(f"\nApp Access Token: {data['access_token'][:50]}...")
                print(f"Token Type: {data.get('token_type', 'bearer')}")
                
                # Try to get app info
                print("\n[*] Fetching app details...")
                app_info_url = f"https://graph.facebook.com/v18.0/{FACEBOOK_CLIENT_ID}"
                app_response = requests.get(app_info_url, params={"access_token": data['access_token']})
                
                if app_response.status_code == 200:
                    app_data = app_response.json()
                    print(f"   App Name: {app_data.get('name', 'N/A')}")
                    print(f"   App ID: {app_data.get('id', 'N/A')}")
                
                return True
            else:
                print("\n[ERROR] Unexpected response format")
                print(f"Response: {data}")
                return False
        else:
            error_data = response.json() if response.text else {}
            print("\n" + "=" * 60)
            print("[FAILED] Facebook credentials are INVALID!")
            print("=" * 60)
            
            if "error" in error_data:
                error = error_data["error"]
                print(f"\nError Code: {error.get('code', 'N/A')}")
                print(f"Error Type: {error.get('type', 'N/A')}")
                print(f"Error Message: {error.get('message', 'Unknown error')}")
                
                # Provide guidance based on error
                if error.get('code') == 190:
                    print("\n[TIP] Invalid App ID or App Secret. Please verify your credentials.")
                elif error.get('code') == 100:
                    print("\n[TIP] App might not be set up correctly in Facebook Developer Console.")
            else:
                print(f"\nRaw Response: {response.text}")
            
            return False
            
    except requests.exceptions.Timeout:
        print("\n[ERROR] Request timed out. Check your internet connection.")
        return False
    except requests.exceptions.RequestException as e:
        print(f"\n[ERROR] Network error: {e}")
        return False
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {e}")
        return False

if __name__ == "__main__":
    print("\n")
    success = test_facebook_credentials()
    print("\n")
    
    if success:
        print("Your Facebook OAuth is ready to use!")
        print("\nNext steps:")
        print("1. Make sure these credentials are in your .env file")
        print("2. Configure your Facebook App's Valid OAuth Redirect URIs:")
        print("   http://localhost:8000/api/v1/auth/facebook/callback")
        print("3. Test the login flow in your frontend")
    else:
        print("Please check your Facebook App settings at:")
        print("https://developers.facebook.com/apps/")
    
    sys.exit(0 if success else 1)
