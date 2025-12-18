import os
import sys
import asyncio
import aiohttp
from dotenv import load_dotenv

# Load environment variables
load_dotenv("backend/.env")

async def test_email_form_data():
    """Test the email API endpoint with form data"""
    print("Testing email API endpoint with form data...")
    
    backend_url = "http://localhost:8000"  # Default backend URL
    email_endpoint = f"{backend_url}/api/v1/emails/form-data"
    
    print(f"📧 Testing email API endpoint: {email_endpoint}")
    
    # Create form data
    form_data = aiohttp.FormData()
    form_data.add_field('to_emails', 'sairajfulsudnar111@gmail.com')
    form_data.add_field('subject', 'Test Email from Backend Fix')
    form_data.add_field('body', 'This is a test email to verify the form data fix.')
    
    try:
        async with aiohttp.ClientSession() as session:
            # Send form data to the email endpoint
            async with session.post(
                email_endpoint,
                data=form_data,
                headers={"Authorization": "Bearer fake-token-for-testing"}
            ) as response:
                print(f"Response status: {response.status}")
                if response.status == 401:
                    print("✅ Email API endpoint exists (requires valid authentication)")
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
                    
    except Exception as e:
        print(f"❌ Error testing email API endpoint: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("Testing email API form data integration...")
    asyncio.run(test_email_form_data())