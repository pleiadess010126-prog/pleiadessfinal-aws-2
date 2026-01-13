"""
Simple Email Configuration Test
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("=" * 60)
print("EMAIL CONFIGURATION TEST")
print("=" * 60)

# Get email settings from .env
smtp_host = os.getenv("SMTP_HOST", "")
smtp_port = os.getenv("SMTP_PORT", "587")
smtp_user = os.getenv("SMTP_USER", "")
smtp_password = os.getenv("SMTP_PASSWORD", "")
from_email = os.getenv("EMAILS_FROM_EMAIL", "")
from_name = os.getenv("EMAILS_FROM_NAME", "Pleiadess")

print()
print("Current Settings in .env:")
print(f"  SMTP_HOST:         {smtp_host if smtp_host else '(NOT SET)'}")
print(f"  SMTP_PORT:         {smtp_port}")
print(f"  SMTP_USER:         {smtp_user if smtp_user else '(NOT SET)'}")
print(f"  SMTP_PASSWORD:     {'*' * min(8, len(smtp_password)) if smtp_password else '(NOT SET)'}")
print(f"  EMAILS_FROM_EMAIL: {from_email if from_email else '(NOT SET)'}")
print(f"  EMAILS_FROM_NAME:  {from_name}")
print()

# Check what's missing
missing = []
if not smtp_host:
    missing.append("SMTP_HOST")
if not smtp_user:
    missing.append("SMTP_USER")
if not smtp_password:
    missing.append("SMTP_PASSWORD")
if not from_email:
    missing.append("EMAILS_FROM_EMAIL")

if missing:
    print("MISSING REQUIRED SETTINGS:")
    for m in missing:
        print(f"  - {m}")
    print()
    print("ACTION REQUIRED: Update your .env file with SMTP settings")
else:
    print("All settings configured! Testing connection...")
    import smtplib
    try:
        port = int(smtp_port)
        if port == 465:
            server = smtplib.SMTP_SSL(smtp_host, port, timeout=10)
        else:
            server = smtplib.SMTP(smtp_host, port, timeout=10)
            server.starttls()
        
        print(f"  Connected to {smtp_host}:{port}")
        server.login(smtp_user, smtp_password)
        print("  Authentication successful!")
        server.quit()
        print()
        print("SUCCESS! Email configuration is working!")
    except Exception as e:
        print(f"  ERROR: {e}")
