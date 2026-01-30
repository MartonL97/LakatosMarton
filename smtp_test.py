#!/usr/bin/env python3
"""
Direct SMTP test to verify Gmail app password authentication
"""
import smtplib
import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
ROOT_DIR = Path(__file__).parent / "backend"
load_dotenv(ROOT_DIR / '.env')

def test_smtp_connection():
    """Test SMTP connection with current credentials"""
    smtp_host = os.environ.get('SMTP_HOST', 'smtp.gmail.com')
    smtp_port = int(os.environ.get('SMTP_PORT', 587))
    smtp_username = os.environ.get('SMTP_USERNAME')
    smtp_password = os.environ.get('SMTP_PASSWORD')
    
    print(f"Testing SMTP connection...")
    print(f"Host: {smtp_host}")
    print(f"Port: {smtp_port}")
    print(f"Username: {smtp_username}")
    print(f"Password: {'*' * len(smtp_password) if smtp_password else 'None'}")
    print(f"Password length: {len(smtp_password) if smtp_password else 0}")
    print()
    
    try:
        print("1. Connecting to SMTP server...")
        server = smtplib.SMTP(smtp_host, smtp_port)
        print("✅ Connected successfully")
        
        print("2. Starting TLS...")
        server.starttls()
        print("✅ TLS started successfully")
        
        print("3. Attempting login...")
        server.login(smtp_username, smtp_password)
        print("✅ Login successful!")
        
        print("4. Closing connection...")
        server.quit()
        print("✅ Connection closed")
        
        return True
        
    except Exception as e:
        print(f"❌ SMTP test failed: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_smtp_connection()
    if success:
        print("\n🎉 SMTP configuration is working correctly!")
    else:
        print("\n💥 SMTP configuration has issues that need to be resolved.")