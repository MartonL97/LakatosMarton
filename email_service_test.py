#!/usr/bin/env python3
"""
Test email service environment variable loading
"""
import sys
import os
from pathlib import Path

# Add backend to path
sys.path.append('/app/backend')

from dotenv import load_dotenv
from email_service import email_service

# Load environment variables the same way as server.py
ROOT_DIR = Path('/app/backend')
load_dotenv(ROOT_DIR / '.env')

def test_email_service_config():
    """Test email service configuration"""
    print("Environment variables from os.environ:")
    print(f"SMTP_HOST: {os.environ.get('SMTP_HOST', 'NOT SET')}")
    print(f"SMTP_PORT: {os.environ.get('SMTP_PORT', 'NOT SET')}")
    print(f"SMTP_USERNAME: {os.environ.get('SMTP_USERNAME', 'NOT SET')}")
    print(f"SMTP_PASSWORD: {'*' * len(os.environ.get('SMTP_PASSWORD', '')) if os.environ.get('SMTP_PASSWORD') else 'NOT SET'}")
    print(f"RECIPIENT_EMAIL: {os.environ.get('RECIPIENT_EMAIL', 'NOT SET')}")
    print()
    
    print("Email service configuration:")
    print(f"smtp_host: {email_service.smtp_host}")
    print(f"smtp_port: {email_service.smtp_port}")
    print(f"smtp_username: {email_service.smtp_username}")
    print(f"smtp_password: {'*' * len(email_service.smtp_password) if email_service.smtp_password else 'NOT SET'}")
    print(f"recipient_email: {email_service.recipient_email}")
    print()
    
    # Test sending an email
    print("Testing email service send_contact_email method...")
    try:
        result = email_service.send_contact_email(
            name="Test User",
            email="test@example.com",
            subject="Test Email",
            message="This is a test email to verify SMTP configuration."
        )
        print(f"Email send result: {result}")
        return result
    except Exception as e:
        print(f"Email send failed with exception: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_email_service_config()
    if success:
        print("\n🎉 Email service is working correctly!")
    else:
        print("\n💥 Email service has issues.")