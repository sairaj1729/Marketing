import os
import sys
from dotenv import load_dotenv

# Add backend to path
sys.path.append("backend")

# Load environment variables
load_dotenv("backend/.env")

from backend.app.config.database import db

def fix_user_document():
    """Fix the user document to match the User model"""
    print("Fixing User Document")
    print("===================")
    
    # Connect to database
    db.connect()
    print("Connected to MongoDB database: linkedin_marketing")
    
    # Get the users collection
    users_collection = db.get_collection("users")
    
    # Find the user document
    user_doc = users_collection.find_one()
    
    if not user_doc:
        print("❌ No user document found!")
        return
    
    print(f"Found user document with email: {user_doc.get('email', 'Unknown')}")
    
    # Check if the document has password_hash but not hashed_password
    if 'password_hash' in user_doc and 'hashed_password' not in user_doc:
        print("Found password_hash field, renaming to hashed_password...")
        
        # Rename password_hash to hashed_password
        update_result = users_collection.update_one(
            {'_id': user_doc['_id']},
            {
                '$rename': {'password_hash': 'hashed_password'},
                '$unset': {'password': ''}  # Remove password field if it exists
            }
        )
        
        if update_result.modified_count > 0:
            print("✅ Successfully renamed password_hash to hashed_password")
        else:
            print("❌ Failed to update user document")
            return
    elif 'hashed_password' in user_doc:
        print("✅ User document already has hashed_password field")
    else:
        print("❌ User document is missing password field entirely")
        return
    
    # Verify the fix
    updated_user_doc = users_collection.find_one({'_id': user_doc['_id']})
    if 'hashed_password' in updated_user_doc:
        print("✅ Verification successful: User document now has hashed_password field")
    else:
        print("❌ Verification failed: User document still missing hashed_password field")
        return
    
    print("\n🎉 User document fixed successfully!")
    print("You should now be able to send emails without authentication issues.")

if __name__ == "__main__":
    fix_user_document()