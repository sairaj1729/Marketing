import asyncio
import sys
import os

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from app.config.database import db
from bson import ObjectId

async def add_member_urn_to_user():
    """Add member URN to existing user document"""
    print("Adding member URN to user document...")
    
    # Connect to database
    db.connect()
    print("Connected to database")
    
    # Get the users collection
    users_collection = db.get_collection("users")
    
    # Find the user
    user = await users_collection.find_one({"email": "test@example.com"})
    if not user:
        print("User not found!")
        return
    
    print(f"Found user: {user['email']}")
    print(f"Current fields: {list(user.keys())}")
    
    # Check if member URN already exists
    if 'linkedin_member_urn' in user:
        print(f"User already has member URN: {user['linkedin_member_urn']}")
        return
    
    # Add a placeholder member URN (you'll need to replace this with your actual URN)
    # The format should be: urn:li:person:YOUR_LINKEDIN_ID
    placeholder_urn = "urn:li:person:YOUR_ACTUAL_LINKEDIN_ID"
    
    result = await users_collection.update_one(
        {"_id": user["_id"]},
        {
            "$set": {
                "linkedin_member_urn": placeholder_urn
            }
        }
    )
    
    print(f"Modified {result.modified_count} document(s)")
    
    # Verify the update
    updated_user = await users_collection.find_one({"_id": user["_id"]})
    if updated_user and 'linkedin_member_urn' in updated_user:
        print(f"Successfully added member URN: {updated_user['linkedin_member_urn']}")
    
    db.close()

if __name__ == "__main__":
    asyncio.run(add_member_urn_to_user())