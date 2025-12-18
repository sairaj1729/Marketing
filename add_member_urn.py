import asyncio
import sys
import os

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from app.config.database import db

async def add_member_urn():
    """Add member URN to existing user document"""
    print("Adding member URN to user document...")
    
    # Connect to database
    db.connect()
    print("Connected to database")
    
    # Get the users collection
    users_collection = db.get_collection("users")
    
    # Update the user document to add a placeholder member URN
    # You'll need to replace this with your actual LinkedIn member URN after reconnecting
    result = await users_collection.update_one(
        {"email": "test@example.com"},
        {
            "$set": {
                "linkedin_member_urn": "urn:li:person:YOUR_ACTUAL_MEMBER_URN_HERE"
            }
        }
    )
    
    print(f"Modified {result.modified_count} document(s)")
    
    # Check the updated user
    user = await users_collection.find_one({"email": "test@example.com"})
    if user:
        print(f"User now has member URN: {'linkedin_member_urn' in user}")
        if 'linkedin_member_urn' in user:
            print(f"Member URN: {user['linkedin_member_urn']}")
    
    db.close()

if __name__ == "__main__":
    asyncio.run(add_member_urn())