import asyncio
import sys
import os
from datetime import datetime
from bson import ObjectId

# Add the backend directory to the Python path
backend_path = os.path.join(os.path.dirname(__file__), "backend")
sys.path.insert(0, backend_path)

from app.config.database import db

async def debug_user_lookup():
    """Debug user lookup to see what's happening"""
    print("Debugging user lookup...")
    
    # Connect to database
    db.connect()
    print("Connected to database")
    
    # Get the users collection
    users_collection = db.get_collection("users")
    
    # List all users
    users = await users_collection.find({}).to_list(length=None)
    print(f"Total users: {len(users)}")
    
    for user in users:
        print(f"User ID: {user['_id']}")
        print(f"User ID type: {type(user['_id'])}")
        print(f"User email: {user['email']}")
        print(f"Has LinkedIn token: {'linkedin_token' in user}")
        if 'linkedin_token' in user:
            print(f"LinkedIn token length: {len(user['linkedin_token'])}")
        print("---")
    
    # Try to find the specific user
    user_id = "6942d7ca41f0e7c29d0e368f"
    print(f"Looking for user with ID: {user_id}")
    
    # Try with string
    user = await users_collection.find_one({"_id": user_id})
    print(f"User found with string ID: {user is not None}")
    
    # Try with ObjectId
    user = await users_collection.find_one({"_id": ObjectId(user_id)})
    print(f"User found with ObjectId: {user is not None}")
    
    if user:
        print(f"User email: {user['email']}")
        print(f"Has LinkedIn token: {'linkedin_token' in user}")

if __name__ == "__main__":
    asyncio.run(debug_user_lookup())