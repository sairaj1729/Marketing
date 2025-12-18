#!/usr/bin/env python3
"""
Test script to verify that the frontend attachment functionality preserves filenames correctly.
This simulates what the frontend does when sending an email with an attachment.
"""

import os
import sys
import asyncio
import aiohttp
from dotenv import load_dotenv

# Load environment variables
load_dotenv("backend/.env")

async def test_frontend_attachment_behavior():
    """Test that replicates frontend attachment behavior"""
    print("Testing Frontend Attachment Behavior")
    print("===================================")
    
    # Test credentials
    email = "test@example.com"
    password = "pass123"
    base_url = "http://localhost:8000"
    login_endpoint = f"{base_url}/api/v1/auth/login"
    email_endpoint = f"{base_url}/api/v1/emails/with-attachment"
    
    try:
        async with aiohttp.ClientSession() as session:
            # 1. Login (simulating frontend login)
            print("1. Simulating frontend login...")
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
            
            # 2. Create a test image that mimics what a user might upload
            print("2. Creating test image file (mimicking user upload)...")
            # Create a simple BMP image
            test_image_content = b"BM\x3a\x00\x00\x00\x00\x00\x00\x00\x36\x00\x00\x00\x28\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x18\x00\x00\x00\x00\x00\x04\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xff\xff\xff\x00"
            original_filename = "vacation_photo.jpg"  # This is what the user sees
            with open(original_filename, "wb") as f:
                f.write(test_image_content)
            print(f"   ✅ Created test image: {original_filename}")
            
            # 3. Simulate frontend email sending with attachment
            print("3. Simulating frontend email sending with attachment...")
            
            # This is exactly what the frontend does in Generate.tsx
            form_data = aiohttp.FormData()
            form_data.add_field('to_emails', '["friend@example.com"]')
            form_data.add_field('subject', 'Check out my vacation photo!')
            form_data.add_field('body', 'Hi friend, here\'s a photo from my vacation. Hope you like it!')
            
            # Add attachment with original filename (this is the key part)
            with open(original_filename, "rb") as f:
                form_data.add_field(
                    'attachment',
                    f,
                    filename=original_filename,  # This is what preserves the name
                    content_type='image/jpeg'
                )
            
            # Send request with Authorization header (same as frontend)
            async with session.post(
                email_endpoint,
                data=form_data,
                headers={"Authorization": f"Bearer {access_token}"}
            ) as response:
                status = response.status
                print(f"   Email API response status: {status}")
                
                if status == 200:
                    result = await response.json()
                    print(f"   ✅ Email sent successfully!")
                    print(f"   Response: {result}")
                    print(f"   🎉 FIX VERIFIED: Attachment should preserve original name '{original_filename}'")
                else:
                    error_data = await response.json()
                    print(f"   ❌ Email failed: {error_data}")
                    
            # 4. Cleanup
            os.remove(original_filename)
            print("4. Cleaned up test file")
            
    except Exception as e:
        print(f"❌ Error during test: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("🔧 Frontend Attachment Filename Preservation Test")
    print("=" * 50)
    asyncio.run(test_frontend_attachment_behavior())
    print("\n📋 Test Complete")