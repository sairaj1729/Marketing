import requests
import json

def test_auth():
    """Test authentication with the new secret key"""
    print("Testing authentication...")
    
    # First, let's try to login to get a fresh token
    login_payload = {
        "username": "test@example.com",
        "password": "pass123"
    }
    
    login_url = "http://localhost:8000/api/v1/auth/login"
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    
    try:
        # Login to get a token
        print("Logging in...")
        login_response = requests.post(login_url, data=login_payload, headers=headers)
        print(f"Login status: {login_response.status_code}")
        
        if login_response.status_code == 200:
            login_data = login_response.json()
            token = login_data.get("access_token")
            print(f"Got token: {token[:20]}...")
            
            # Now test the scheduled posts endpoint
            scheduled_url = "http://localhost:8000/api/v1/posts/scheduled"
            auth_headers = {
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            }
            
            # Try to get scheduled posts
            print("Testing scheduled posts endpoint...")
            scheduled_response = requests.get(scheduled_url, headers=auth_headers)
            print(f"Scheduled posts status: {scheduled_response.status_code}")
            
            if scheduled_response.status_code == 200:
                print("✅ Authentication is working!")
                data = scheduled_response.json()
                print(f"Found {len(data)} scheduled posts")
            else:
                print(f"❌ Error: {scheduled_response.text}")
        else:
            print(f"❌ Login failed: {login_response.text}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_auth()