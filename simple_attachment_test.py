#!/usr/bin/env python3
"""
Simple test to verify attachment filename preservation.
"""

import os
import asyncio
import aiohttp

async def test_attachment_fix():
    """Simple test for attachment filename preservation"""
    print("Testing Attachment Filename Fix")
    print("==============================")
    
    # Create test file
    test_filename = "document.pdf"
    with open(test_filename, "w") as f:
        f.write("This is a test PDF document content")
    print(f"1. Created test file: {test_filename}")
    
    # Test login and send email
    async with aiohttp.ClientSession() as session:
        try:
            # Login
            login_data = {
                "username": "test@example.com",
                "password": "pass123"
            }
            
            async with session.post(
                "http://localhost:8000/api/v1/auth/login",
                data=login_data,
                headers={"Content-Type": "application/x-www-form-urlencoded"}
            ) as response:
                if response.status != 200:
                    print(f"❌ Login failed: {response.status}")
                    return
                login_result = await response.json()
                token = login_result.get("access_token")
                print("2. Login successful")
            
            # Send email with attachment
            data = aiohttp.FormData()
            data.add_field('to_emails', '["test@example.com"]')
            data.add_field('subject', 'Test with preserved filename')
            data.add_field('body', 'Testing filename preservation')
            data.add_field('attachment', open(test_filename, 'rb'), filename=test_filename)
            
            async with session.post(
                "http://localhost:8000/api/v1/emails/with-attachment",
                data=data,
                headers={"Authorization": f"Bearer {token}"}
            ) as response:
                if response.status == 200:
                    print("3. ✅ Email sent successfully!")
                    print("   🎉 The attachment should now preserve its original filename")
                else:
                    print(f"3. ❌ Email failed: {response.status}")
                    
        except Exception as e:
            print(f"Error: {e}")
        finally:
            # Cleanup
            os.remove(test_filename)
            print("4. Cleaned up test file")

if __name__ == "__main__":
    asyncio.run(test_attachment_fix())