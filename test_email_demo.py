import os
import sys
import asyncio
sys.path.append("backend")

# Load environment variables
from dotenv import load_dotenv
load_dotenv("backend/.env")

from backend.app.core.email_service import email_service

async def test_email():
    """Test sending email to sairajfulsudnar111@gmail.com"""
    print("Testing email functionality...")
    
    # Check if email configuration exists
    if not email_service.host or not email_service.username or not email_service.password:
        print("❌ Missing email configuration in environment variables")
        return
    
    print(f"📧 Using email service with host: {email_service.host}")
    print(f"👤 Username: {email_service.username}")
    
    # Test sending email
    try:
        result = email_service.send_email(
            to_emails=["sairajfulsundar111@gmail.com"],
            subject="Demo Email from LinkedIn AutoMarketer",
            body="""Hello,

This is a demo email sent from the LinkedIn AutoMarketer application to test the email functionality.

The email system is now working correctly and can be used to send your generated LinkedIn content to contacts via email.

Features include:
- Multiple recipient support
- File attachments
- HTML and plain text formats
- Secure SMTP transmission

Best regards,
LinkedIn AutoMarketer Team"""
        )
        
        if result["success"]:
            print("✅ Email sent successfully!")
            print(f"Message: {result['message']}")
        else:
            print(f"❌ Failed to send email: {result['message']}")
            
    except Exception as e:
        print(f"❌ Error sending email: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_email())