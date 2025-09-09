"""
Configuration settings for SMS Management System
"""

import os
from decouple import config

# Database settings
DATABASE_URL = config('DATABASE_URL', default='sqlite:///./sms.db')

# API settings
API_V1_STR = "/api"
PROJECT_NAME = "SMS Management System"
VERSION = "1.0.0"

# Security settings
SECRET_KEY = config('SECRET_KEY', default='your-secret-key-here')
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# CORS settings
BACKEND_CORS_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:8000",
    "http://localhost:8080",
]

# SMS Provider settings
SMS_PROVIDER_URL = config('SMS_PROVIDER_URL', default='')
SMS_PROVIDER_API_KEY = config('SMS_PROVIDER_API_KEY', default='')
SMS_PROVIDER_USERNAME = config('SMS_PROVIDER_USERNAME', default='')

# Rate limiting
RATE_LIMIT_PER_MINUTE = 100

# Logging
LOG_LEVEL = config('LOG_LEVEL', default='INFO')
LOG_FILE = config('LOG_FILE', default='logs/sms.log')
