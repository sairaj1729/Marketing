import os
import sys
import asyncio
import aiohttp
from dotenv import load_dotenv

# Load environment variables
load_dotenv("backend/.env")

async def test_filename_preservation():
    """Test that filename preservation works correctly"""
    print("Testing Filename Preservation")
    print("==========================")
    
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
            
            # 2. Create a simple test image file with a descriptive name
            print("2. Creating test image file with descriptive name...")
            test_image_content = b"BM\x3a\x00\x00\x00\x00\x00\x00\x00\x36\x00\x00\x00\x28\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x18\x00\x00\x00\x00\x00\x04\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xff\xff\xff\x00"
            test_filename = "my_important_image.bmp"
            with open(test_filename, "wb") as f:
                f.write(test_image_content)
            print(f"   ✅ Created test image file: {test_filename}")
            
            # 3. Send email with attachment
            print("3. Sending email with attachment...")
            
            # Create form data properly
            data = aiohttp.FormData()
            data.add_field('to_emails', '["test@example.com"]')
            data.add_field('subject', 'Test Email with Named Attachment')
            data.add_field('body', 'This test verifies that the original filename is preserved.')
            
            # Add the image attachment with the original name
            with open(test_filename, "rb") as f:
                data.add_field(
                    'attachment', 
                    f,
                    filename=test_filename,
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
                    print(f"   ✅ Email sent successfully!")
                    print(f"   Response: {email_result}")
                    print(f"   📌 The attachment should now be named '{test_filename}' instead of 'tmp...'")
                else:
                    error_text = await response.text()
                    print(f"   ❌ Email failed: {error_text}")
                    
            # 4. Clean up test file
            os.remove(test_filename)
            print("4. Cleaned up test file")
                    
    except Exception as e:
        print(f"❌ Error during filename preservation test: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_filename_preservation())