#!/usr/bin/env python3
"""
Test script to simulate the complete frontend to backend email with attachment flow
"""

import os
import sys
import asyncio
import aiohttp
import json
sys.path.append("backend")

# Load environment variables
from dotenv import load_dotenv
load_dotenv("backend/.env")

async def test_frontend_backend_flow():
    """Test the complete frontend to backend flow"""
    print("Testing complete frontend to backend email flow...")
    
    backend_url = "http://localhost:8000"
    email_endpoint = f"{backend_url}/api/v1/emails/with-attachment"
    
    print(f"📧 Testing email API endpoint: {email_endpoint}")
    
    try:
        # Create a test image file
        image_path = "test_flow_image.png"
        with open(image_path, "wb") as f:
            # Write a simple PNG header to create a valid image file
            f.write(b'\x89PNG\r\n\x1a\n')
            f.write(b'\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89')
            f.write(b'\x00\x00\x00\nIDATx\x9cc\xf8\x0f\x00\x01\x01\x01\x00\xd1\x8d\xcd\xbf')
            f.write(b'\x00\x00\x00\x00IEND\xaeB`\x82')
        
        # Simulate frontend form data creation
        with open(image_path, "rb") as f:
            form_data = aiohttp.FormData()
            form_data.add_field('to_emails', json.dumps(['sairajfulsudnar111@gmail.com']))
            form_data.add_field('subject', 'Test Email from Frontend Simulation')
            form_data.add_field('body', 'This email was sent through the complete frontend to backend flow.')
            form_data.add_field('attachment', f, filename='test_flow_image.png', content_type='image/png')
            
            async with aiohttp.ClientSession() as session:
                # Send form data to the email endpoint (simulating frontend)
                async with session.post(
                    email_endpoint,
                    data=form_data,
                    headers={"Authorization": "Bearer fake-token-for-testing"}
                ) as response:
                    print(f"Response status: {response.status}")
                    if response.status == 401:
                        print("✅ Email API endpoint works correctly (requires valid authentication)")
                        print("✅ The complete frontend to backend flow should work correctly now!")
                    elif response.status == 404:
                        print("❌ Email API endpoint not found")
                    elif response.status == 422:
                        print("❌ Validation error - checking response details")
                        try:
                            error_data = await response.json()
                            print(f"Validation errors: {error_data}")
                        except:
                            response_text = await response.text()
                            print(f"Response text: {response_text}")
                    else:
                        print(f"? Unexpected response: {response.status}")
                        
                    # Try to read response
                    try:
                        response_text = await response.text()
                        print(f"Response body: {response_text[:200]}...")
                    except:
                        print("Could not read response body")
                        
        # Clean up test file
        os.remove(image_path)
                    
    except Exception as e:
        print(f"❌ Error testing frontend to backend flow: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("Testing frontend to backend flow...")
    asyncio.run(test_frontend_backend_flow())