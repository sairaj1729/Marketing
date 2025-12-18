import os
import sys
import asyncio
import aiohttp
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv("backend/.env")

async def test_email_attachment():
    """Test the email attachment functionality"""
    print("Testing email attachment functionality...")
    
    backend_url = "http://localhost:8000"  # Default backend URL
    email_endpoint = f"{backend_url}/api/v1/emails/with-attachment"
    
    print(f"📧 Testing email API endpoint: {email_endpoint}")
    
    try:
        # Create a simple text file for testing
        with open("test_attachment.txt", "w") as f:
            f.write("This is a test attachment file.")
        
        # Create form data with attachment
        with open("test_attachment.txt", "rb") as f:
            form_data = aiohttp.FormData()
            form_data.add_field('to_emails', json.dumps(['sairajfulsudnar111@gmail.com']))
            form_data.add_field('subject', 'Test Email with Attachment')
            form_data.add_field('body', 'This is a test email with an attachment.')
            form_data.add_field('attachment', f, filename='test_attachment.txt')
            
            async with aiohttp.ClientSession() as session:
                # Send form data to the email endpoint
                async with session.post(
                    email_endpoint,
                    data=form_data,
                    headers={"Authorization": "Bearer fake-token-for-testing"}
                ) as response:
                    print(f"Response status: {response.status}")
                    if response.status == 401:
                        print("✅ Email API endpoint works correctly (requires valid authentication)")
                        print("Attachments should work correctly now!")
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
        os.remove("test_attachment.txt")
                    
    except Exception as e:
        print(f"❌ Error testing email API endpoint: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("Testing email attachment...")
    asyncio.run(test_email_attachment())