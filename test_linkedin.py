import os
import sys
sys.path.append("backend")

# Load environment variables
from dotenv import load_dotenv
load_dotenv("backend/.env")

from backend.app.core.linkedin_service import linkedin_service

# Test LinkedIn connection
def test_linkedin_connection():
    # Use the access token from environment
    access_token = os.getenv("LINKEDIN_ACCESS_TOKEN")
    member_urn = os.getenv("LINKEDIN_MEMBER_URN")
    
    if not access_token or not member_urn:
        print("Missing LinkedIn credentials in environment variables")
        return
    
    print(f"Testing LinkedIn connection with member URN: {member_urn}")
    
    # Test getting user profile
    try:
        profile = linkedin_service.get_user_profile(access_token)
        print(f"User profile: {profile}")
    except Exception as e:
        print(f"Error getting user profile: {e}")
    
    # Test posting content
    try:
        result = linkedin_service.post_content(
            access_token=access_token,
            member_urn=member_urn,
            content="Test post from LinkedIn Auto Marketer"
        )
        print(f"Post result: {result}")
    except Exception as e:
        print(f"Error posting content: {e}")

if __name__ == "__main__":
    test_linkedin_connection()