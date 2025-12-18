import os
import sys
import asyncio
import aiohttp
from dotenv import load_dotenv
from pymongo import MongoClient

# Load environment variables
load_dotenv("backend/.env")

async def verify_linkedin_requirement():
    """Verify if LinkedIn credentials are required for email sending"""
    print("Verifying LinkedIn Requirement for Email Sending")
    print("==============================================")
    
    # Test credentials
    email = "test@example.com"
    password = "pass123"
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
                if response.status != 200:
                    print(f"   ❌ Login failed with status {response.status}")
                    return
                
                login_result = await response.json()
                access_token = login_result.get("access_token")
                print("   ✅ Login successful")
            
            # 2. Check user document for LinkedIn credentials
            print("2. Checking user LinkedIn credentials...")
            client = MongoClient("mongodb://localhost:27017")
            db = client["linkedin_marketing"]
            users_collection = db["users"]
            
            user_doc = users_collection.find_one({"email": email})
            has_linkedin_token = user_doc.get("linkedin_token") if user_doc else None
            print(f"   LinkedIn token present: {'✅ YES' if has_linkedin_token else '❌ NO'}")
            
            # 3. Create a simple test image file
            print("3. Creating test image file...")
            test_image_content = b"BM\x3a\x00\x00\x00\x00\x00\x00\x00\x36\x00\x00\x00\x28\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x18\x00\x00\x00\x00\x00\x04\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xff\xff\xff\x00"
            with open("test_image.bmp", "wb") as f:
                f.write(test_image_content)
            print("   ✅ Created test image file")
            
            # 4. Send email with attachment (without LinkedIn credentials)
            print("4. Sending email with attachment (no LinkedIn required)...")
            
            # Create form data properly
            data = aiohttp.FormData()
            data.add_field('to_emails', '["test@example.com"]')
            data.add_field('subject', 'Test Email - LinkedIn Credential Check')
            data.add_field('body', 'This test verifies if LinkedIn credentials are required for email sending.')
            
            # Add the image attachment
            data.add_field(
                'attachment', 
                open("test_image.bmp", "rb"),
                filename='test_image.bmp',
                content_type='image/bmp'
            )
            
            async with session.post(
                email_endpoint,
                data=data,
                headers={"Authorization": f"Bearer {access_token}"}
            ) as response:
                email_status = response.status
                print(f"   Email status: {email_status}")
                
                if email_status == 200:
                    email_result = await response.json()
                    print(f"   ✅ Email sent successfully WITHOUT LinkedIn credentials!")
                    print(f"   Response: {email_result}")
                    print(f"   📌 CONCLUSION: LinkedIn credentials are NOT required for email sending")
                else:
                    error_text = await response.text()
                    print(f"   ❌ Email failed: {error_text}")
                    print(f"   📌 CONCLUSION: LinkedIn credentials might be required")
                    
            # 5. Clean up test file
            os.remove("test_image.bmp")
            print("5. Cleaned up test file")
                    
    except Exception as e:
        print(f"❌ Error during verification: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(verify_linkedin_requirement())