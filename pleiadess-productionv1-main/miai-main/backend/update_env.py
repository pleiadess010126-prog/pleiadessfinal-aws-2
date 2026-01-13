"""
Database Environment Configuration Tool
Easily switch between local SQLite and remote PostgreSQL RDS
"""
import os
import sys


def read_existing_env():
    """Read existing .env file and return as dictionary"""
    existing_env = {}
    env_path = ".env"
    if os.path.exists(env_path):
        with open(env_path, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    existing_env[key.strip()] = value.strip()
    return existing_env


def get_user_choice():
    """Get user's database preference"""
    print("\n" + "="*60)
    print("  DATABASE CONFIGURATION TOOL")
    print("="*60)
    print("\nSelect database environment:")
    print("  [1] Local (SQLite) - For development")
    print("  [2] Production (PostgreSQL RDS) - For AWS deployment")
    print("  [3] Keep current setting")
    print("="*60)
    
    choice = input("\nEnter your choice (1/2/3): ").strip()
    return choice


def create_env_file(environment, existing_env):
    """Create .env file with specified environment"""
    
    # Determine environment value
    if environment == "1":
        env_value = "local"
    elif environment == "2":
        env_value = "production"
    else:
        env_value = existing_env.get('ENVIRONMENT', 'local')
    
    # New .env content
    new_env_content = f"""# =====================================================
# ENVIRONMENT CONFIGURATION
# Simple switch between local SQLite and AWS RDS PostgreSQL
# =====================================================

# ENVIRONMENT SWITCH: Change this value to switch databases
# - Set to "local" for SQLite (local development)
# - Set to "production" for PostgreSQL RDS (AWS remote)
ENVIRONMENT={env_value}

# Project Info
PROJECT_NAME=Pleiadess
VERSION=1.0.0
API_V1_STR=/api/v1

# Security
SECRET_KEY={existing_env.get('SECRET_KEY', 'dev-secret-key-change-in-production-123456789')}
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=10080

# CORS - Frontend URLs
ALLOWED_ORIGINS=["http://localhost:3000","http://localhost:5173","http://localhost:5174","http://127.0.0.1:3000","http://127.0.0.1:5173","http://127.0.0.1:5174"]

# =====================================================
# DATABASE CONFIGURATION
# =====================================================

# LOCAL DATABASE (MySQL) - Used when ENVIRONMENT=local
# The app will auto-construct the connection URL from these components
MYSQL_HOST={existing_env.get('MYSQL_HOST', 'localhost')}
MYSQL_USER={existing_env.get('MYSQL_USER', 'root')}
MYSQL_PASSWORD={existing_env.get('MYSQL_PASSWORD', '')}
MYSQL_DATABASE={existing_env.get('MYSQL_DATABASE', 'pleiadess')}
MYSQL_PORT=3306

# REMOTE DATABASE (PostgreSQL RDS) - Used when ENVIRONMENT=production
# The app will auto-construct the connection URL from these components
DB_HOST={existing_env.get('DB_HOST', '')}
DB_USER={existing_env.get('DB_USER', 'postgres')}
DB_PASSWORD={existing_env.get('DB_PASSWORD', '')}
DB_NAME={existing_env.get('DB_NAME', 'pleiadess')}
DB_PORT=5432

# =====================================================
# ADDITIONAL SETTINGS
# =====================================================

# Platform Settings
PLATFORM_COMMISSION_PERCENTAGE=15.0

# File Upload
MAX_UPLOAD_SIZE=10485760
UPLOAD_DIR=uploads

# JWT
JWT_SECRET={existing_env.get('JWT_SECRET', '')}

# API Keys
GEMINI_API_KEY={existing_env.get('GEMINI_API_KEY', '')}

# Redis
REDIS_URL={existing_env.get('REDIS_URL', 'redis://localhost:6379/0')}

# Email Configuration
SMTP_HOST={existing_env.get('SMTP_HOST', '')}
SMTP_PORT={existing_env.get('SMTP_PORT', '587')}
SMTP_USER={existing_env.get('SMTP_USER', '')}
SMTP_PASSWORD={existing_env.get('SMTP_PASSWORD', '')}
EMAILS_FROM_EMAIL={existing_env.get('EMAILS_FROM_EMAIL', '')}
EMAILS_FROM_NAME={existing_env.get('EMAILS_FROM_NAME', '')}

# Payment Gateways
STRIPE_API_KEY={existing_env.get('STRIPE_API_KEY', '')}
STRIPE_WEBHOOK_SECRET={existing_env.get('STRIPE_WEBHOOK_SECRET', '')}
RAZORPAY_KEY_ID={existing_env.get('RAZORPAY_KEY_ID', '')}
RAZORPAY_KEY_SECRET={existing_env.get('RAZORPAY_KEY_SECRET', '')}
PAYPAL_CLIENT_ID={existing_env.get('PAYPAL_CLIENT_ID', '')}
PAYPAL_CLIENT_SECRET={existing_env.get('PAYPAL_CLIENT_SECRET', '')}

# Social Media API Keys
INSTAGRAM_CLIENT_ID={existing_env.get('INSTAGRAM_CLIENT_ID', '')}
INSTAGRAM_CLIENT_SECRET={existing_env.get('INSTAGRAM_CLIENT_SECRET', '')}
YOUTUBE_API_KEY={existing_env.get('YOUTUBE_API_KEY', '')}
TIKTOK_CLIENT_KEY={existing_env.get('TIKTOK_CLIENT_KEY', '')}

# OAuth API Keys
GOOGLE_CLIENT_ID={existing_env.get('GOOGLE_CLIENT_ID', '')}
GOOGLE_CLIENT_SECRET={existing_env.get('GOOGLE_CLIENT_SECRET', '')}
FACEBOOK_CLIENT_ID={existing_env.get('FACEBOOK_CLIENT_ID', '')}
FACEBOOK_CLIENT_SECRET={existing_env.get('FACEBOOK_CLIENT_SECRET', '')}
TWITTER_CLIENT_ID={existing_env.get('TWITTER_CLIENT_ID', '')}
TWITTER_CLIENT_SECRET={existing_env.get('TWITTER_CLIENT_SECRET', '')}
LINKEDIN_CLIENT_ID={existing_env.get('LINKEDIN_CLIENT_ID', '')}
LINKEDIN_CLIENT_SECRET={existing_env.get('LINKEDIN_CLIENT_SECRET', '')}
"""
    
    # Write new .env
    with open(".env", 'w') as f:
        f.write(new_env_content)
    
    return env_value


def display_summary(env_value, existing_env):
    """Display configuration summary"""
    print("\n" + "="*60)
    print("  ✅ CONFIGURATION COMPLETE")
    print("="*60)
    
    if env_value == "local":
        print("\n📍 Active Database: LOCAL (MySQL)")
        mysql_host = existing_env.get('MYSQL_HOST', 'localhost')
        mysql_db = existing_env.get('MYSQL_DATABASE', 'pleiadess')
        mysql_user = existing_env.get('MYSQL_USER', 'root')
        print(f"   Host: {mysql_host}")
        print(f"   Database: {mysql_db}")
        print(f"   User: {mysql_user}")
        print("\n💡 This is perfect for local development!")
        print("⚠️  Make sure MySQL is installed and running locally!")
    else:
        db_host = existing_env.get('DB_HOST', 'RDS_HOST')
        db_name = existing_env.get('DB_NAME', 'pleiadess')
        db_user = existing_env.get('DB_USER', 'postgres')
        print("\n📍 Active Database: PRODUCTION (PostgreSQL RDS)")
        print(f"   Host: {db_host}")
        print(f"   Database: {db_name}")
        print(f"   User: {db_user}")
        print("\n⚠️  Make sure your RDS credentials are correct!")
    
    print("\n" + "="*60)
    print("  HOW TO SWITCH DATABASES")
    print("="*60)
    print("\n1. Manual Method:")
    print("   - Open .env file")
    print("   - Change ENVIRONMENT=local (for MySQL)")
    print("   - Change ENVIRONMENT=production (for PostgreSQL)")
    print("   - Restart backend server")
    
    print("\n2. Using this script:")
    print("   - Run: python update_env.py")
    
    print("\n" + "="*60)
    print("\n📚 For more details, see DATABASE_CONFIG.md")
    print("\n")


def main():
    """Main execution function"""
    # Check if running in non-interactive mode
    if len(sys.argv) > 1:
        if sys.argv[1] == "--local":
            choice = "1"
        elif sys.argv[1] == "--production":
            choice = "2"
        else:
            print("Usage: python update_env.py [--local|--production]")
            return
    else:
        # Interactive mode
        choice = get_user_choice()
    
    # Read existing environment
    existing_env = read_existing_env()
    
    # Create .env file
    env_value = create_env_file(choice, existing_env)
    
    # Display summary
    display_summary(env_value, existing_env)


if __name__ == "__main__":
    main()
