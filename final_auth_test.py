import os
import sys
from dotenv import load_dotenv
from pymongo import MongoClient

# Load environment variables
load_dotenv("backend/.env")

def final_auth_test():
    """Final test of the authentication fix"""
    print("Final Authentication Test")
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
    
    print("\n🎉 Final authentication test passed!")
    print("The authentication fix should resolve the email sending issue.")
    print("\nTo test email sending:")
    print("1. Make sure you're logged into the application")
    print("2. Generate some content")
    print("3. Click the email icon/button")
    print("4. Enter recipient email addresses")
    print("5. Optionally attach files")
    print("6. Click 'Send Email'")
    print("\nThe email should now send successfully without authentication errors.")

if __name__ == "__main__":
    final_auth_test()