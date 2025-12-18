import os
import sys
from dotenv import load_dotenv
from pymongo import MongoClient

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
        print("✅ User document has correct hashed_password field")
    else:
        print("❌ No hashed_password field found!")
        
        # Check if there's a password_hash field
        if 'password_hash' in user_doc:
            print(f"Found password_hash field: {user_doc['password_hash'][:50]}...")
        if 'password' in user_doc:
            print(f"Found plain password field: {user_doc['password'][:50]}...")
    
    # Check other fields
    required_fields = ['email', 'hashed_password']
    missing_fields = [field for field in required_fields if field not in user_doc]
    
    if missing_fields:
        print(f"❌ Missing required fields: {missing_fields}")
    else:
        print("✅ All required fields present")

if __name__ == "__main__":
    inspect_user_document()