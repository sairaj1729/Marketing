import os
import sys
sys.path.append("backend")

# Load environment variables
from dotenv import load_dotenv
load_dotenv("backend/.env")

from pymongo import MongoClient
from datetime import datetime
from backend.app.core.security import get_password_hash

def create_user_correct_hash():
    """Create a user with correct password hashing"""
    print("Creating User with Correct Hash")
    print("=============================")
    
    # Connect to MongoDB
    client = MongoClient("mongodb://localhost:27017")
    db = client["linkedin_marketing"]
    users_collection = db["users"]
    
    # User data
    email = "test@example.com"
    password = "pass123"
    
    # Hash password using the correct method
    hashed_password = get_password_hash(password)
    
    # Create user document
    user_doc = {
        "email": email,
        "hashed_password": hashed_password,
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }
    
    # Delete existing user
    result = users_collection.delete_one({"email": email})
    if result.deleted_count > 0:
        print(f"Deleted existing user: {email}")
    
    # Insert new user
    result = users_collection.insert_one(user_doc)
    if result.inserted_id:
        print(f"✅ Created user with correct hash: {email}")
        print(f"   User ID: {result.inserted_id}")
        print(f"   Hashed password: {hashed_password[:50]}...")
    else:
        print("❌ Failed to create user")

if __name__ == "__main__":
    create_user_correct_hash()