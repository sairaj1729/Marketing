import os
import sys
from dotenv import load_dotenv
from pymongo import MongoClient
from datetime import datetime
from backend.app.core.security import get_password_hash

# Load environment variables
load_dotenv("backend/.env")

def create_clean_user():
    """Create a clean user document"""
    print("Creating Clean User Document")
    print("==========================")
    
    # Connect to MongoDB
    client = MongoClient("mongodb://localhost:27017")
    db = client["linkedin_marketing"]
    users_collection = db["users"]
    
    # User data
    email = "test@example.com"
    password = "pass123"
    
    # Hash password
    hashed_password = get_password_hash(password)
    
    # Create clean user document matching the User model
    clean_user_doc = {
        "email": email,
        "hashed_password": hashed_password,
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }
    
    # Delete existing user
    result = users_collection.delete_one({"email": email})
    if result.deleted_count > 0:
        print(f"Deleted existing user: {email}")
    
    # Insert clean user
    result = users_collection.insert_one(clean_user_doc)
    if result.inserted_id:
        print(f"✅ Created clean user: {email}")
        print(f"   User ID: {result.inserted_id}")
    else:
        print("❌ Failed to create clean user")

if __name__ == "__main__":
    create_clean_user()