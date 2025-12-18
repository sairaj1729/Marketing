import os
import sys
import asyncio
import aiohttp
from dotenv import load_dotenv

# Load environment variables
load_dotenv("backend/.env")

async def test_attachment_functionality():
    """Test that attachment functionality works correctly"""
    print("Testing Attachment Functionality")
    print("===============================")
    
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
            
            # 2. Create a simple test image file
            print("2. Creating test image file...")
            test_image_content = b"BM\x3a\x00\x00\x00\x00\x00\x00\x00\x36\x00\x00\x00\x28\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x18\x00\x00\x00\x00\x00\x04\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xff\xff\xff\x00"
            with open("test_image.bmp", "wb") as f:
                f.write(test_image_content)
            print("   ✅ Created test image file")
            
            # 3. Send email with attachment
            print("3. Sending email with attachment...")
            
            # Create form data
            form_data = aiohttp.FormData()
            form_data.add_field('to_emails', '["test@example.com"]')
            form_data.add_field('subject', 'Test Email with Image Attachment')
            form_data.add_field('body', 'This is a test email with an image attachment.')
            
            # Add the image attachment
            with open("test_image.bmp", "rb") as f:
                form_data.add_field(
                    'attachment', 
                    f,
                    filename='test_image.bmp',
                    content_type='image/bmp'
                )
            
            async with session.post(
                email_endpoint,
                data=form_data,
                headers={"Authorization": f"Bearer {access_token}"}
            ) as response:
                email_status = response.status
                print(f"   Email status: {email_status}")
                
                if email_status == 200:
                    email_result = await response.json()
                    print(f"   ✅ Email sent successfully!")
                    print(f"   Response: {email_result}")
                else:
                    error_text = await response.text()
                    print(f"   ❌ Email failed: {error_text}")
                    
            # 4. Clean up test file
            os.remove("test_image.bmp")
            print("4. Cleaned up test file")
                    
    except Exception as e:
        print(f"❌ Error during attachment test: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_attachment_functionality())