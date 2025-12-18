import asyncio
import sys
import os

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.config.database import db

async def check_user_details():
    try:
        # Connect to database
        db.connect()
        
        # Get users collection
        users_collection = db.get_collection("users")
        
        # Find the user
        user = await users_collection.find_one({"email": "test@example.com"})
        
        if not user:
            print("User not found")
            return
            
        print(f"User email: {user['email']}")
        print(f"User ID: {user['_id']}")
        print(f"Has LinkedIn token: {'Yes' if user.get('linkedin_token') else 'No'}")
        if user.get('linkedin_token'):
            print(f"LinkedIn token: {user['linkedin_token'][:20]}...")  # Show first 20 chars
        print(f"Has LinkedIn member URN: {'Yes' if user.get('linkedin_member_urn') else 'No'}")
        if user.get('linkedin_member_urn'):
            print(f"LinkedIn member URN: {user['linkedin_member_urn']}")
        print(f"Has LinkedIn profile: {'Yes' if user.get('linkedin_profile') else 'No'}")
        if user.get('linkedin_profile'):
            print(f"LinkedIn profile: {user['linkedin_profile']}")
            
    except Exception as e:
        print(f"Error checking user details: {e}")
    finally:
        if db.client:
            db.close()

if __name__ == "__main__":
    asyncio.run(check_user_details())