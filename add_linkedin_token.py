import asyncio
import sys
import os

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from app.config.database import db

async def add_linkedin_token():
    """Add LinkedIn token to user document"""
    print("Adding LinkedIn token to user document...")
    
    # Connect to database
    db.connect()
    print("Connected to database")
    
    # Get the users collection
    users_collection = db.get_collection("users")
    
    # Update the user document to add LinkedIn token
    result = await users_collection.update_one(
        {"email": "test@example.com"},
        {
            "$set": {
                "linkedin_token": "fake-token-for-testing"
            }
        }
    )
    
    print(f"Modified {result.modified_count} document(s)")
    
    # Verify the update
    user = await users_collection.find_one({"email": "test@example.com"})
    if user:
        print(f"User now has LinkedIn token: {user.get('linkedin_token', 'Not found')}")
    
    db.close()

if __name__ == "__main__":
    asyncio.run(add_linkedin_token())