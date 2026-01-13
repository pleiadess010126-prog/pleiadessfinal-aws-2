"""
Test Gmail SMTP Connection
"""
import smtplib

# Email settings provided by user
SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587
SMTP_USER = "pleiadess010126@gmail.com"
SMTP_PASSWORD = "Barani@2311"
FROM_EMAIL = "pleiadess010126@gmail.com"

print("=" * 60)
print("TESTING GMAIL SMTP CONNECTION")
print("=" * 60)
print()
print(f"Host: {SMTP_HOST}")
print(f"Port: {SMTP_PORT}")
print(f"User: {SMTP_USER}")
print()

try:
    print("Connecting to Gmail SMTP server...")
    server = smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=15)
    server.set_debuglevel(0)  # Set to 1 for verbose output
    
    print("Starting TLS...")
    server.starttls()
    
    print("Attempting login...")
    server.login(SMTP_USER, SMTP_PASSWORD)
    
    print()
    print("=" * 60)
    print("SUCCESS! Email configuration is working!")
    print("=" * 60)
    server.quit()
    
except smtplib.SMTPAuthenticationError as e:
    print()
    print("=" * 60)
    print("AUTHENTICATION FAILED")
    print("=" * 60)
    print()
    print(f"Error: {e}")
    print()
    print("This is likely because Gmail blocks regular passwords for SMTP.")
    print()
    print("TO FIX THIS, you need to create a Gmail App Password:")
    print()
    print("1. Go to: https://myaccount.google.com/security")
    print("2. Enable 2-Step Verification (if not already enabled)")
    print("3. Go to: https://myaccount.google.com/apppasswords")
    print("4. Select 'Mail' as the app and 'Windows Computer' as device")
    print("5. Click 'Generate' - you'll get a 16-character password")
    print("6. Use that password instead of 'Barani@2311' in your .env file")
    print()
    print("The App Password will look like: 'abcd efgh ijkl mnop'")
    print("Use it WITHOUT spaces in your .env: SMTP_PASSWORD=abcdefghijklmnop")
    
except Exception as e:
    print()
    print(f"ERROR: {e}")
    print()
