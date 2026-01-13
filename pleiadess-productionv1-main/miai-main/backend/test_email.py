"""
Test Email Configuration Script
Tests the SMTP settings from .env file
"""
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_email_config():
    """Test email configuration and send a test email"""
    
    # Get email settings from .env
    smtp_host = os.getenv("SMTP_HOST", "")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_user = os.getenv("SMTP_USER", "")
    smtp_password = os.getenv("SMTP_PASSWORD", "")
    from_email = os.getenv("EMAILS_FROM_EMAIL", "")
    from_name = os.getenv("EMAILS_FROM_NAME", "Pleiadess")
    
    print("=" * 60)
    print("📧 EMAIL CONFIGURATION TEST")
    print("=" * 60)
    print()
    print("Current Settings:")
    print(f"  SMTP Host:     {smtp_host or '(not set)'}")
    print(f"  SMTP Port:     {smtp_port}")
    print(f"  SMTP User:     {smtp_user or '(not set)'}")
    print(f"  SMTP Password: {'*' * len(smtp_password) if smtp_password else '(not set)'}")
    print(f"  From Email:    {from_email or '(not set)'}")
    print(f"  From Name:     {from_name}")
    print()
    
    # Validate required settings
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
        print("❌ Missing required settings:")
        for m in missing:
            print(f"   - {m}")
        print()
        print("Please update your .env file with the required SMTP settings.")
        return False
    
    print("✅ All required settings are configured!")
    print()
    
    # Test SMTP connection
    print("Testing SMTP connection...")
    try:
        if smtp_port == 465:
            # SSL connection
            server = smtplib.SMTP_SSL(smtp_host, smtp_port, timeout=10)
        else:
            # TLS connection
            server = smtplib.SMTP(smtp_host, smtp_port, timeout=10)
            server.starttls()
        
        print(f"  ✅ Connected to {smtp_host}:{smtp_port}")
        
        # Try to login
        server.login(smtp_user, smtp_password)
        print(f"  ✅ Authentication successful")
        
        server.quit()
        print()
        print("=" * 60)
        print("✅ EMAIL CONFIGURATION IS WORKING!")
        print("=" * 60)
        
        # Ask if user wants to send a test email
        test_recipient = input("\nEnter an email address to send a test email (or press Enter to skip): ").strip()
        
        if test_recipient:
            send_test_email(smtp_host, smtp_port, smtp_user, smtp_password, from_email, from_name, test_recipient)
        
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        print(f"  ❌ Authentication failed: {e}")
        print()
        print("Possible causes:")
        print("  - Incorrect username or password")
        print("  - For Gmail: Enable 'Less secure app access' or use App Password")
        print("  - For Outlook: May need App-specific password")
        return False
        
    except smtplib.SMTPConnectError as e:
        print(f"  ❌ Connection failed: {e}")
        print()
        print("Possible causes:")
        print("  - Wrong SMTP host or port")
        print("  - Firewall blocking the connection")
        print("  - SMTP server is down")
        return False
        
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return False


def send_test_email(smtp_host, smtp_port, smtp_user, smtp_password, from_email, from_name, to_email):
    """Send a test email"""
    print(f"\nSending test email to {to_email}...")
    
    try:
        # Create message
        msg = MIMEMultipart('alternative')
        msg['Subject'] = "🎉 Pleiadess - Email Configuration Test"
        msg['From'] = f"{from_name} <{from_email}>"
        msg['To'] = to_email
        
        # Plain text version
        text = """
Hello!

This is a test email from Pleiadess.

Your email configuration is working correctly!

Best regards,
The Pleiadess Team
        """
        
        # HTML version
        html = """
        <html>
        <body style="font-family: 'Inter', Arial, sans-serif; background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); padding: 40px;">
            <div style="max-width: 600px; margin: 0 auto; background: #ffffff; border-radius: 16px; overflow: hidden; box-shadow: 0 20px 40px rgba(0,0,0,0.3);">
                <div style="background: linear-gradient(135deg, #9400FF 0%, #FF0080 100%); padding: 30px; text-align: center;">
                    <h1 style="color: white; margin: 0; font-size: 28px;">✨ Pleiadess</h1>
                    <p style="color: rgba(255,255,255,0.9); margin: 10px 0 0 0;">Email Configuration Test</p>
                </div>
                <div style="padding: 40px;">
                    <h2 style="color: #333; margin-top: 0;">🎉 Success!</h2>
                    <p style="color: #666; font-size: 16px; line-height: 1.6;">
                        Your email configuration is working correctly! You can now send emails from your Pleiadess application.
                    </p>
                    <div style="background: #f8f9fa; border-radius: 8px; padding: 20px; margin: 20px 0;">
                        <p style="color: #888; margin: 0; font-size: 14px;">
                            <strong>SMTP Host:</strong> """ + smtp_host + """<br>
                            <strong>SMTP Port:</strong> """ + str(smtp_port) + """<br>
                            <strong>From:</strong> """ + from_email + """
                        </p>
                    </div>
                    <p style="color: #666; font-size: 14px;">
                        Best regards,<br>
                        <strong>The Pleiadess Team</strong>
                    </p>
                </div>
                <div style="background: #f8f9fa; padding: 20px; text-align: center;">
                    <p style="color: #888; margin: 0; font-size: 12px;">
                        This is a test email from Pleiadess - Creator Connect Platform
                    </p>
                </div>
            </div>
        </body>
        </html>
        """
        
        part1 = MIMEText(text, 'plain')
        part2 = MIMEText(html, 'html')
        msg.attach(part1)
        msg.attach(part2)
        
        # Connect and send
        if smtp_port == 465:
            server = smtplib.SMTP_SSL(smtp_host, smtp_port, timeout=10)
        else:
            server = smtplib.SMTP(smtp_host, smtp_port, timeout=10)
            server.starttls()
        
        server.login(smtp_user, smtp_password)
        server.sendmail(from_email, to_email, msg.as_string())
        server.quit()
        
        print(f"✅ Test email sent successfully to {to_email}!")
        print("   Check your inbox (and spam folder) for the test email.")
        
    except Exception as e:
        print(f"❌ Failed to send test email: {e}")


if __name__ == "__main__":
    test_email_config()
