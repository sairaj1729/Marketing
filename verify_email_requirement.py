import os
import sys
import asyncio
from dotenv import load_dotenv

# Add backend to path
sys.path.append("backend")

# Load environment variables
load_dotenv("backend/.env")

from backend.app.core.email_service import email_service

def test_email_service():
    """Test the email service directly without any LinkedIn credentials"""
    print("Testing email service directly...")
    
    # Check if email configuration exists
    if not email_service.host or not email_service.username or not email_service.password:
        print("❌ Missing email configuration in environment variables")
        return
    
    print(f"📧 Using email service with host: {email_service.host}")
    print(f"👤 Username: {email_service.username}")
    
    # Test sending email directly without LinkedIn credentials
    try:
        result = email_service.send_email(
            to_emails=["test@example.com"],
            subject="Test Email - No LinkedIn Required",
            body="""This is a test email to verify that LinkedIn credentials are NOT required for sending emails.
            
The email service uses standard SMTP authentication and does not depend on LinkedIn credentials.
            
Best regards,
LinkedIn AutoMarketer Team"""
        )
        
        if result["success"]:
            print("✅ Email service works without LinkedIn credentials!")
            print(f"Message: {result['message']}")
        else:
            print(f"❌ Email service failed: {result['message']}")
            
    except Exception as e:
        print(f"❌ Error testing email service: {e}")

if __name__ == "__main__":
    test_email_service()