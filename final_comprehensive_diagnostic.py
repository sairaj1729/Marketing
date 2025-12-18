import os
import sys
import asyncio
import aiohttp
from dotenv import load_dotenv
from pymongo import MongoClient
import jwt
from backend.app.config.settings import settings
from backend.app.core.security import verify_password, get_password_hash

# Load environment variables
load_dotenv("backend/.env")

def check_backend_configuration():
    """Check all backend configuration"""
    print("=== BACKEND CONFIGURATION CHECK ===")
    
    # 1. Check SECRET_KEY
    secret_key = getattr(settings, 'SECRET_KEY', None)
    print(f"1. SECRET_KEY: {'✅ SET' if secret_key else '❌ MISSING'}")
    if secret_key:
        print(f"   Value: {secret_key[:20]}...")
    
    # 2. Check database connection
    try:
        client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=2000)
        client.server_info()  # Will raise an exception if can't connect
        print("2. Database connection: ✅ CONNECTED")
    except Exception as e:
        print(f"2. Database connection: ❌ FAILED - {e}")
        return False
    
    # 3. Check user document
    db = client["linkedin_marketing"]
    users_collection = db["users"]
    user_doc = users_collection.find_one()
    
    if not user_doc:
        print("3. User document: ❌ NOT FOUND")
        return False
    
    print("3. User document: ✅ FOUND")
    print(f"   Email: {user_doc.get('email', 'Unknown')}")
    
    # 4. Check password field
    if 'hashed_password' not in user_doc:
        print("4. Password field: ❌ MISSING 'hashed_password'")
        return False
    
    print("4. Password field: ✅ CORRECT ('hashed_password')")
    
    # 5. Test password verification
    hashed_password = user_doc['hashed_password']
    try:
        # Test with correct password
        is_valid = verify_password("pass123", hashed_password)
        print(f"5. Password verification: {'✅ WORKS' if is_valid else '❌ FAILED'}")
    except Exception as e:
        print(f"5. Password verification: ❌ ERROR - {e}")
        return False
    
    return True

async def test_full_authentication_flow():
    """Test the complete authentication flow"""
    print("\n=== FULL AUTHENTICATION FLOW TEST ===")
    
    email = "test@example.com"
    password = "pass123"
    base_url = "http://localhost:8000"
    login_endpoint = f"{base_url}/api/v1/auth/login"
    email_endpoint = f"{base_url}/api/v1/emails/with-attachment"
    
    try:
        async with aiohttp.ClientSession() as session:
            # 1. Test login
            print("1. Testing login...")
            login_data = {"username": email, "password": password}
            
            async with session.post(
                login_endpoint,
                data=login_data,
                headers={"Content-Type": "application/x-www-form-urlencoded"}
            ) as response:
                login_status = response.status
                print(f"   Login status: {login_status}")
                
                if login_status != 200:
                    error_text = await response.text()
                    print(f"   Login error: {error_text}")
                    return False
                
                login_result = await response.json()
                access_token = login_result.get("access_token")
                
                if not access_token:
                    print("   ❌ No access token received")
                    return False
                
                print("   Login: ✅ SUCCESSFUL")
                print(f"   Token length: {len(access_token)} characters")
            
            # 2. Test token validity by decoding it
            print("2. Testing token validity...")
            try:
                decoded = jwt.decode(access_token, settings.SECRET_KEY, algorithms=["HS256"])
                print("   Token validation: ✅ VALID")
                print(f"   Token payload: {decoded}")
            except Exception as e:
                print(f"   Token validation: ❌ INVALID - {e}")
                return False
            
            # 3. Test email endpoint with token
            print("3. Testing email endpoint...")
            form_data = aiohttp.FormData()
            form_data.add_field('to_emails', '["test@example.com"]')
            form_data.add_field('subject', 'Diagnostic Test Email')
            form_data.add_field('body', 'This is a diagnostic test email.')
            
            async with session.post(
                email_endpoint,
                data=form_data,
                headers={"Authorization": f"Bearer {access_token}"}
            ) as response:
                email_status = response.status
                print(f"   Email status: {email_status}")
                
                if email_status == 200:
                    print("   Email endpoint: ✅ WORKS")
                    return True
                else:
                    error_text = await response.text()
                    print(f"   Email error: {error_text}")
                    return False
                    
    except Exception as e:
        print(f"❌ Flow test error: {e}")
        return False

def check_frontend_issues():
    """Check for common frontend issues"""
    print("\n=== FRONTEND ISSUE CHECK ===")
    print("Common frontend issues that cause 401 errors:")
    print("1. Outdated/invalid token in localStorage")
    print("2. Token not being sent in Authorization header")
    print("3. Token expiration")
    print("4. CORS issues")
    print("\nRecommended fixes:")
    print("1. Clear browser cache and localStorage")
    print("2. Log out and log back in")
    print("3. Check browser console for CORS errors")
    print("4. Verify token is being sent correctly")

async def main():
    """Run all diagnostics"""
    print("FINAL COMPREHENSIVE DIAGNOSTIC")
    print("=" * 50)
    
    # Check backend configuration
    backend_ok = check_backend_configuration()
    
    if not backend_ok:
        print("\n❌ BACKEND ISSUES DETECTED")
        print("Please fix backend issues before proceeding")
        return
    
    print("\n✅ BACKEND CONFIGURATION OK")
    
    # Test full authentication flow
    flow_ok = await test_full_authentication_flow()
    
    if flow_ok:
        print("\n✅ ALL SYSTEMS WORKING CORRECTLY")
        print("\nThe backend authentication system is functioning properly.")
        print("The issue is likely with the frontend token.")
    else:
        print("\n❌ AUTHENTICATION FLOW ISSUES")
        print("There are problems with the authentication flow.")
    
    # Check frontend issues
    check_frontend_issues()
    
    print("\n" + "=" * 50)
    print("DIAGNOSTIC COMPLETE")

if __name__ == "__main__":
    asyncio.run(main())