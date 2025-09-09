import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    # Twilio Configuration - Load from environment variables
    TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID', 'AC81a625764c409d511798333317e35fd4')
    TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN', '1d291d154e884b69fbf52eda90c76b3b')
    TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER', '+19787230450')
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'sms-sender-secret-key-2024')
    DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'
    
    # App Configuration
    MAX_MESSAGE_LENGTH = int(os.getenv('MAX_MESSAGE_LENGTH', '1600'))  # Twilio SMS character limit
    ALLOWED_EXTENSIONS = set(os.getenv('ALLOWED_EXTENSIONS', 'txt,pdf,png,jpg,jpeg,gif').split(','))

