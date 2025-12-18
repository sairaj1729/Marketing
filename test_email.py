import os
import sys
sys.path.append("backend")

# Load environment variables
from dotenv import load_dotenv
load_dotenv("backend/.env")

from backend.app.core.email_service import email_service

# Test email sending
def test_email():
    # Use the email configuration from environment
    if not email_service.host or not email_service.username or not email_service.password:
        print("Missing email configuration in environment variables")
        return
    
    print(f"Testing email service with host: {email_service.host}")
    
    # Test sending email
    try:
        result = email_service.send_email(
            to_emails=["sairajfulsundar111@gmail.com"],
            subject="Test Email from LinkedIn AutoMarketer",
            body="This is a test email sent from the LinkedIn AutoMarketer application."
        )
        print(f"Email result: {result}")
    except Exception as e:
        print(f"Error sending email: {e}")

if __name__ == "__main__":
    test_email()