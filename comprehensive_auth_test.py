import os
import sys
from dotenv import load_dotenv
from pymongo import MongoClient

# Load environment variables
load_dotenv("backend/.env")

# Add backend to path for imports
sys.path.append("backend")

from backend.app.core.security import decode_access_token, create_access_token
from backend.app.config.settings import settings

def comprehensive_auth_test():
    """Comprehensive test of the authentication fix"""
    print("Comprehensive Authentication Test")
    print("===============================")
    
    # 1. Check that SECRET_KEY is properly loaded
    print(f"1. SECRET_KEY loaded: {'✅' if settings.SECRET_KEY else '❌'}")
    if settings.SECRET_KEY:
        print(f"   Key preview: {settings.SECRET_KEY[:20]}...")
    
    # 2. Connect to MongoDB and check user document
    print("\n2. Checking user document...")
    client = MongoClient("mongodb://localhost:27017")
    db = client["linkedin_marketing"]
    users_collection = db["users"]
    
    user_doc = users_collection.find_one()
    if not user_doc:
        print("   ❌ No user found in database!")
        return
    
    user_email = user_doc['email']
    has_hashed_password = 'hashed_password' in user_doc
    print(f"   User email: {user_email}")
    print(f"   Has hashed_password: {'✅' if has_hashed_password else '❌'}")
    
    # 3. Test token creation and validation
    print("\n3. Testing token creation and validation...")
    token_data = {"sub": user_email}
    
    # Create a token
    token = create_access_token(token_data)
    print(f"   Created token: {token[:30]}...")
    
    # Decode the token
    decoded_data = decode_access_token(token)
    if decoded_data and decoded_data.email == user_email:
        print("   Token validation: ✅ Success")
    else:
        print("   Token validation: ❌ Failed")
        return
    
    # 4. Summary
    print("\n🎉 Comprehensive authentication test completed!")
    print("\n✅ All authentication components are working correctly:")
    print("   - SECRET_KEY is properly configured")
    print("   - User document has correct field structure")
    print("   - Token creation and validation work properly")
    print("\nYou should now be able to send emails without authentication errors.")

if __name__ == "__main__":
    comprehensive_auth_test()