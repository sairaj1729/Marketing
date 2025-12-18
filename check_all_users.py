import os
import sys
from dotenv import load_dotenv
from pymongo import MongoClient

# Load environment variables
load_dotenv("backend/.env")

def check_all_users():
    """Check all users in the database for proper field structure"""
    print("Checking All Users in Database")
    print("=============================")
    
    # Connect to MongoDB directly
    client = MongoClient("mongodb://localhost:27017")
    db = client["linkedin_marketing"]
    users_collection = db["users"]
    
    print("Connected to MongoDB database: linkedin_marketing")
    
    # Count total users
    user_count = users_collection.count_documents({})
    print(f"Total users in database: {user_count}")
    
    if user_count == 0:
        print("❌ No users found in database!")
        return
    
    # Check each user document
    users = users_collection.find()
    fixed_count = 0
    
    for i, user_doc in enumerate(users, 1):
        print(f"\n--- User {i} ---")
        print(f"Email: {user_doc.get('email', 'Unknown')}")
        
        # Check for password fields
        has_hashed_password = 'hashed_password' in user_doc
        has_password_hash = 'password_hash' in user_doc
        has_plain_password = 'password' in user_doc
        
        print(f"Has hashed_password: {'✅' if has_hashed_password else '❌'}")
        print(f"Has password_hash: {'⚠️' if has_password_hash else '❌'}")
        print(f"Has plain password: {'⚠️' if has_plain_password else '❌'}")
        
        # If user has password_hash but not hashed_password, fix it
        if has_password_hash and not has_hashed_password:
            print("🔧 Fixing user document...")
            update_result = users_collection.update_one(
                {'_id': user_doc['_id']},
                {
                    '$rename': {'password_hash': 'hashed_password'},
                    '$unset': {'password': ''}  # Remove plain password if it exists
                }
            )
            
            if update_result.modified_count > 0:
                print("✅ Successfully fixed user document")
                fixed_count += 1
            else:
                print("❌ Failed to fix user document")
        
        # If user has plain password but not hashed_password, this is a bigger issue
        elif has_plain_password and not has_hashed_password:
            print("🚨 User has plain password but no hashed password - security risk!")
    
    print(f"\n📊 Summary:")
    print(f"Total users checked: {user_count}")
    print(f"Users fixed: {fixed_count}")
    
    if fixed_count > 0:
        print("\n🔄 Please restart the backend server for changes to take effect.")
    else:
        print("\n✅ All users have correct field structure.")

if __name__ == "__main__":
    check_all_users()