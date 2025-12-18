import os
import sys
from dotenv import load_dotenv
from pymongo import MongoClient

# Load environment variables
load_dotenv("backend/.env")

from backend.app.core.security import decode_access_token, create_access_token

def simple_auth_test():
    """Simple test of the authentication fix"""
    print("Simple Authentication Test")
    print("========================")
    
    # Connect to MongoDB directly
    client = MongoClient("mongodb://localhost:27017")
    db = client["linkedin_marketing"]
    users_collection = db["users"]
    
    print("Connected to MongoDB database: linkedin_marketing")
    
    # Get a user from the database
    user_doc = users_collection.find_one()
    
    if not user_doc:
        print("❌ No user found in database!")
        return
    
    user_email = user_doc['email']
    print(f"Testing with user: {user_email}")
    
    # Check that the user now has hashed_password
    if 'hashed_password' in user_doc:
        print("✅ User document has hashed_password field (fix applied)")
    else:
        print("❌ User document still missing hashed_password field")
        return
    
    # Create a token for this user
    token_data = {"sub": user_email}
    token = create_access_token(token_data)
    print(f"✅ Created token: {token[:30]}...")
    
    # Test decoding the token
    decoded_data = decode_access_token(token)
    if decoded_data and decoded_data.email == user_email:
        print("✅ Token decoding successful")
    else:
        print("❌ Token decoding failed")
        return
    
    print("\n🎉 Simple authentication test passed!")
    print("The authentication fix should resolve the email sending issue.")

if __name__ == "__main__":
    simple_auth_test()