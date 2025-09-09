import os

class Config:
    # Twilio Configuration - Thông tin thực tế từ Twilio Console
    TWILIO_ACCOUNT_SID = 'AC81a625764c409d511798333317e35fd4'
    TWILIO_AUTH_TOKEN = '1d291d154e884b69fbf52eda90c76b3b'
    TWILIO_PHONE_NUMBER = '+19787230450'
    
    # Flask Configuration
    SECRET_KEY = 'sms-sender-secret-key-2024'
    DEBUG = True
    
    # App Configuration
    MAX_MESSAGE_LENGTH = 1600  # Twilio SMS character limit
    ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'}

