import asyncio
import sys
import os

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from app.core.linkedin_service import linkedin_service
from app.config.database import db

async def test_linkedin_post():
    """Test LinkedIn posting functionality"""
    print("Testing LinkedIn posting functionality...")
    
    # Connect to database
    db.connect()
    print("Connected to database")
    
    # Get a user with LinkedIn token
    users_collection = db.get_collection("users")
    user = await users_collection.find_one({"linkedin_token": {"$exists": True}})
    
    if not user:
        print("No user with LinkedIn token found")
        return
    
    print(f"Found user: {user['email']}")
    print(f"Has LinkedIn token: {'linkedin_token' in user}")
    print(f"Has LinkedIn member URN: {'linkedin_member_urn' in user}")
    
    if 'linkedin_member_urn' in user:
        print(f"Member URN: {user['linkedin_member_urn']}")
    
    # Test posting to LinkedIn
    print("Testing LinkedIn post...")
    result = linkedin_service.post_content(
        user["linkedin_token"],
        user.get("linkedin_member_urn", "urn:li:person:unknown"),
        "Test post from LinkedIn AutoMarketer"
    )
    
    print(f"Post result: {result}")

if __name__ == "__main__":
    asyncio.run(test_linkedin_post())