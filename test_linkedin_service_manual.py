import sys
import os

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from app.core.linkedin_service import linkedin_service

def test_linkedin_service():
    """Test LinkedIn service with fake credentials"""
    print("Testing LinkedIn service...")
    
    # Test with fake credentials
    result = linkedin_service.post_content(
        "fake-token-for-testing",
        "urn:li:person:test-user-123",
        "This is a test post to verify the LinkedIn service is working correctly."
    )
    
    print(f"LinkedIn service result: {result}")
    
    if result.get("success"):
        print("✅ LinkedIn service is working correctly!")
    else:
        print("❌ LinkedIn service failed:")
        print(f"   Error: {result.get('message', 'Unknown error')}")

if __name__ == "__main__":
    test_linkedin_service()