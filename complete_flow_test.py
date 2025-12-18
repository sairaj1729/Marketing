import os
import sys
import asyncio
import aiohttp
from dotenv import load_dotenv

# Load environment variables
load_dotenv("backend/.env")

async def complete_flow_test():
    """Test the complete flow from login to sending email"""
    print("Complete Flow Test")
    print("==================")
    
    # Test credentials
    email = "test@example.com"
    password = "pass123"
    
    # Endpoints
    base_url = "http://localhost:8000"
    login_endpoint = f"{base_url}/api/v1/auth/login"
    email_endpoint = f"{base_url}/api/v1/emails/with-attachment"
    
    try:
        async with aiohttp.ClientSession() as session:
            # 1. Login
            print("1. Logging in...")
            login_data = {
                "username": email,
                "password": password
            }
            
            async with session.post(
                login_endpoint,
                data=login_data,
                headers={"Content-Type": "application/x-www-form-urlencoded"}
            ) as response:
                print(f"   Login status: {response.status}")
                
                if response.status != 200:
                    error_text = await response.text()
                    print(f"   Login failed: {error_text}")
                    return
                
                login_result = await response.json()
                access_token = login_result.get("access_token")
                
                if not access_token:
                    print("   ❌ No access token received")
                    return
                
                print(f"   ✅ Login successful")
                print(f"   Token: {access_token[:50]}...")
            
            # 2. Send email with attachment
            print("\n2. Sending email...")
            
            # Create form data
            form_data = aiohttp.FormData()
            form_data.add_field('to_emails', '["test@example.com"]')
            form_data.add_field('subject', 'Test Email from Complete Flow')
            form_data.add_field('body', 'This is a test email sent from the complete flow test.')
            
            async with session.post(
                email_endpoint,
                data=form_data,
                headers={"Authorization": f"Bearer {access_token}"}
            ) as response:
                print(f"   Email status: {response.status}")
                
                if response.status == 200:
                    email_result = await response.json()
                    print(f"   ✅ Email sent successfully!")
                    print(f"   Response: {email_result}")
                else:
                    error_text = await response.text()
                    print(f"   ❌ Email failed: {error_text}")
                    
    except Exception as e:
        print(f"❌ Error during complete flow test: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(complete_flow_test())