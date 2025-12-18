import os
import sys
from dotenv import load_dotenv
from pymongo import MongoClient
from backend.app.core.security import verify_password, get_password_hash

# Load environment variables
load_dotenv("backend/.env")

def inspect_user_document():
    """Inspect the user document in detail"""
    print("Inspecting User Document")
    print("======================")
    
    # Connect to MongoDB
    client = MongoClient("mongodb://localhost:27017")
    db = client["linkedin_marketing"]
    users_collection = db["users"]
    
    # Get the user document
    user_doc = users_collection.find_one()
    if not user_doc:
        print("❌ No user found in database!")
        return
    
    print(f"User email: {user_doc.get('email', 'Unknown')}")
    print(f"Document keys: {list(user_doc.keys())}")
    
    # Check password field
    if 'hashed_password' in user_doc:
        hashed_password = user_doc['hashed_password']
        print(f"Hashed password: {hashed_password[:50]}...")
        
        # Test password verification
        test_password = "pass123"
        is_valid = verify_password(test_password, hashed_password)
        print(f"Password 'pass123' verification: {'✅ Valid' if is_valid else '❌ Invalid'}")
        
        # Test with wrong password
        is_invalid = verify_password("wrongpassword", hashed_password)
        print(f"Password 'wrongpassword' verification: {'✅ Valid' if is_invalid else '❌ Invalid'}")
    else:
        print("❌ No hashed_password field found!")
        
        # Check if there's a password_hash field
        if 'password_hash' in user_doc:
            print(f"Found password_hash field: {user_doc['password_hash'][:50]}...")
        if 'password' in user_doc:
            print(f"Found plain password field: {user_doc['password'][:50]}...")

if __name__ == "__main__":
    inspect_user_document()