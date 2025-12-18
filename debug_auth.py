import os
import sys
import asyncio
from dotenv import load_dotenv

# Add backend to path
sys.path.append("backend")

# Load environment variables
load_dotenv("backend/.env")

from backend.app.core.security import decode_access_token, create_access_token
from backend.app.utils.helpers import get_user_by_email
from backend.app.config.database import db

async def debug_authentication():
    """Debug the authentication system"""
    print("Debugging Authentication System")
    print("==============================")
    
    # Connect to database
    db.connect()
    print("Connected to MongoDB database: linkedin_marketing")
    
    # Check if there are users in the database
    users_collection = db.get_collection("users")
    user_count = await users_collection.count_documents({})
    print(f"Number of users in database: {user_count}")
    
    if user_count == 0:
        print("❌ No users found in database!")
        return
    
    # Get the first user
    user_doc = await users_collection.find_one()
    print(f"Sample user document keys: {list(user_doc.keys())}")
    
    # Check if user has required fields
    required_fields = ['email', 'hashed_password']
    missing_fields = [field for field in required_fields if field not in user_doc]
    
    if missing_fields:
        print(f"❌ User document missing required fields: {missing_fields}")
        print("This could be causing the authentication failure.")
        return
    
    print(f"✅ User has required fields: email={user_doc['email']}")
    
    # Test token creation and validation
    print("\nTesting token creation and validation...")
    test_email = user_doc['email']
    token_data = {"sub": test_email}
    
    # Create a new token
    token = create_access_token(token_data)
    print(f"✅ Created test token: {token[:30]}...")
    
    # Try to decode the token
    decoded_data = decode_access_token(token)
    if decoded_data and decoded_data.email == test_email:
        print("✅ Token encoding/decoding works correctly")
    else:
        print("❌ Token encoding/decoding failed")
        return
    
    # Try to get user by email
    print("\nTesting user lookup...")
    user = await get_user_by_email(test_email)
    if user:
        print(f"✅ User lookup successful: {user.email}")
        print(f"   Has LinkedIn token: {'Yes' if user.linkedin_token else 'No'}")
    else:
        print("❌ User lookup failed")
        return
    
    print("\n✅ Authentication system appears to be working correctly!")
    print("The issue might be with the token being sent from the frontend.")

if __name__ == "__main__":
    asyncio.run(debug_authentication())