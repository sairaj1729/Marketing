import requests
import json

def test_full_integration():
    # Test backend endpoints
    base_url = "http://localhost:8004"
    
    print("=== Testing Backend Endpoints ===")
    
    # Test health endpoint
    print("Testing health endpoint...")
    response = requests.get(f"{base_url}/health")
    print(f"Health endpoint status: {response.status_code}")
    print(f"Health endpoint response: {response.json()}")
    
    # Test root endpoint
    print("\nTesting root endpoint...")
    response = requests.get(f"{base_url}/")
    print(f"Root endpoint status: {response.status_code}")
    print(f"Root endpoint response: {response.json()}")
    
    # Test public generate endpoint
    print("\nTesting public generate endpoint...")
    payload = {
        "topic": "AI Innovation",
        "tone": "professional",
        "audience": "tech professionals"
    }
    response = requests.post(f"{base_url}/api/v1/posts/generate-public", json=payload)
    print(f"Generate endpoint status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Generated post preview: {data['post'][:100]}...")
    else:
        print(f"Error: {response.text}")
    
    print("\n=== Testing Frontend Accessibility ===")
    
    # Test frontend
    frontend_url = "http://localhost:8082"
    try:
        response = requests.get(frontend_url)
        print(f"Frontend status: {response.status_code}")
        if response.status_code == 200:
            print("Frontend is accessible!")
        else:
            print(f"Frontend error: {response.text}")
    except Exception as e:
        print(f"Error accessing frontend: {e}")
    
    print("\n=== Integration Test Completed ===")

if __name__ == "__main__":
    test_full_integration()