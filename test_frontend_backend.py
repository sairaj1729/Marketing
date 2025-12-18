import requests
import json

def test_frontend_backend_integration():
    # Test the public generate endpoint
    url = "http://localhost:8004/api/v1/posts/generate-public"
    
    payload = {
        "topic": "Web Development",
        "tone": "professional",
        "audience": "developers"
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    print("Testing frontend-backend integration...")
    print(f"Calling endpoint: {url}")
    print(f"Payload: {payload}")
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("Response:")
            print(json.dumps(data, indent=2))
            
            # Check if it's a sample post
            post_content = data.get('post', '')
            if "New Insights on" in post_content or "The Future of" in post_content:
                print("\n⚠️  Info: Received sample/dummy content (no API keys configured)")
                print("💡 To get real AI-generated content, configure API keys in backend/.env")
            else:
                print("\n✅ Success: Received real AI-generated content")
        else:
            print(f"Error: {response.text}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_frontend_backend_integration()