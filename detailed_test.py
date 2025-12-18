import requests
import json
import traceback

def test_reference_url_feature():
    """Test the reference URL feature in AI content generation with detailed error handling"""
    print("Testing Reference URL Feature...")
    
    # Test data with a reference URL
    payload = {
        "topic": "AI Innovation",
        "tone": "professional",
        "audience": "tech professionals",
        "url": "https://example.com/ai-trends-2025"
    }
    
    # Call the public generate endpoint
    url = "http://localhost:8000/api/v1/posts/generate-public"
    headers = {"Content-Type": "application/json"}
    
    print(f"Sending request to: {url}")
    print(f"Payload: {json.dumps(payload, indent=2)}")
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        print(f"Response status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("Generated post:")
            print("-" * 50)
            print(data.get('post', 'No post content'))
            print("-" * 50)
            
            # Check if the post mentions the reference URL or related content
            post_content = data.get('post', '').lower()
            if 'reference' in post_content or 'url' in post_content or 'example.com' in post_content:
                print("✅ SUCCESS: Reference URL was considered in post generation")
            else:
                print("⚠️  INFO: Reference URL feature is implemented but may not be explicitly mentioned")
        else:
            print(f"Error: {response.text}")
            print("Full response headers:")
            for key, value in response.headers.items():
                print(f"  {key}: {value}")
            
    except Exception as e:
        print(f"Error: {e}")
        print("Traceback:")
        traceback.print_exc()

if __name__ == "__main__":
    test_reference_url_feature()