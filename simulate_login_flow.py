import os
import sys
import asyncio
import aiohttp
from dotenv import load_dotenv
from pymongo import MongoClient

# Load environment variables
load_dotenv("backend/.env")

async def simulate_login_flow():
    """Simulate the complete login flow to identify token issues"""
    print("Simulating Login Flow")
    print("====================")
    
    # Connect to MongoDB to get user credentials
    client = MongoClient("mongodb://localhost:27017")
    db = client["linkedin_marketing"]
    users_collection = db["users"]
    
    user_doc = users_collection.find_one()
    if not user_doc:
        print("❌ No user found in database!")
        return
    
    user_email = user_doc.get('email', 'test@example.com')
    print(f"Using user: {user_email}")
    
    # For testing purposes, we'll need to know the password
    # Since we can't retrieve plain text passwords, let's assume a test password
    # In a real scenario, you would know the actual password
    test_password = "pass123"  # Common test password used in the codebase
    
    # Test the login endpoint
    login_endpoint = "http://localhost:8000/api/v1/auth/login"
    print(f"\n1. Testing login endpoint: {login_endpoint}")
    
    try:
        async with aiohttp.ClientSession() as session:
            # Send login request
            async with session.post(
                login_endpoint,
                data={
                    "username": user_email,
                    "password": test_password
                },
                headers={"Content-Type": "application/x-www-form-urlencoded"}
            ) as response:
                print(f"   Login response status: {response.status}")
                
                if response.status == 200:
                    login_data = await response.json()
                    print(f"   Login response: {login_data}")
                    
                    # Extract the token
                    access_token = login_data.get("access_token")
                    if access_token:
                        print(f"   Access token: {access_token[:50]}...")
                        
                        # Test the email endpoint with this token
                        print(f"\n2. Testing email endpoint with login token...")
                        email_endpoint = "http://localhost:8000/api/v1/emails/with-attachment"
                        
                        # Create form data
                        form_data = aiohttp.FormData()
                        form_data.add_field('to_emails', '["test@example.com"]')
                        form_data.add_field('subject', 'Test Email')
                        form_data.add_field('body', 'This is a test email')
                        
                        async with session.post(
                            email_endpoint,
                            data=form_data,
                            headers={"Authorization": f"Bearer {access_token}"}
                        ) as email_response:
                            print(f"   Email response status: {email_response.status}")
                            
                            if email_response.status == 200:
                                email_data = await email_response.json()
                                print(f"   ✅ Email endpoint works with login token!")
                                print(f"   Email response: {email_data}")
                            elif email_response.status == 401:
                                error_data = await email_response.json()
                                print(f"   ❌ Email endpoint still returns 401 with login token")
                                print(f"   Error: {error_data}")
                            else:
                                print(f"   ❌ Unexpected email response: {email_response.status}")
                    else:
                        print("   ❌ No access token in login response")
                elif response.status == 401:
                    error_data = await response.json()
                    print(f"   ❌ Login failed with 401")
                    print(f"   Error: {error_data}")
                    
                    # Try with a different password
                    print(f"\n3. Trying with default password 'password'...")
                    async with session.post(
                        login_endpoint,
                        data={
                            "username": user_email,
                            "password": "password"
                        },
                        headers={"Content-Type": "application/x-www-form-urlencoded"}
                    ) as retry_response:
                        print(f"   Retry response status: {retry_response.status}")
                        if retry_response.status == 200:
                            print("   ✅ Login works with 'password'")
                        else:
                            print("   ❌ Login still fails")
                else:
                    print(f"   ❌ Unexpected login response: {response.status}")
                    
    except Exception as e:
        print(f"❌ Error during login flow simulation: {e}")

if __name__ == "__main__":
    asyncio.run(simulate_login_flow())