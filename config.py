"""
DFG DEEP FINANCE GROUP - Configuration Module
Configuration settings for the application.
"""

import os


class DevelopmentConfig:
    """Development configuration settings."""
    
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dfg-dev-secret-key-do-not-use-in-production')
    DEBUG = os.environ.get('FLASK_DEBUG', '').lower() in ('true', '1', 'yes')
    TESTING = os.environ.get('FLASK_ENV', 'development') == 'testing'
    
    # Cloudflare settings
    CLOUDFLARE_WORKER_NAME = os.environ.get('CF_WORKER_NAME', 'dfg-deep-finance')
    CLOUDFLARE_ENVIRONMENT = os.environ.get('CF_ENV', 'development')
    D1_DATABASE_NAME = os.environ.get('CF_D1_DATABASE', 'dfg_finance')
    
    # API settings
    API_VERSION = 'v1'
    RATE_LIMIT_PER_MINUTE = int(os.environ.get('RATE_LIMIT_PER_MINUTE', '60'))
    
    # Financial settings
    CURRENCY = 'INR'
    PAISE_MULTIPLIER = 100  # 1 INR = 100 paise
    
    # Security settings
    BCRYPT_ROUNDS = 13  # For password hashing
    JWT_EXPIRATION_HOURS = 24
    REFRESH_TOKEN_EXPIRATION_DAYS = 30
    
    # Notification settings
    EMAIL_ENABLED = os.environ.get('EMAIL_ENABLED', 'False').lower() == 'true'
    WHATSAPP_ENABLED = os.environ.get('WHATSAPP_ENABLED', 'False').lower() == 'true'
    
    # Default values
    DEFAULT_DUE_DATE_DAY = 5  # 5th of month
    DEFAULT_GRACE_PERIOD_DAYS = 3
    DEFAULT_ALERT_PERCENTAGE = 80  # Budget alert at 80%


class ProductionConfig(DevelopmentConfig):
    """Production configuration settings."""
    
    DEBUG = False
    TESTING = False
    
    # Production-specific settings
    SECRET_KEY = os.environ.get('SECRET_KEY', '')
    CLOUDFLARE_WORKER_NAME = os.environ.get('CF_WORKER_NAME', 'dfg-deep-finance-prod')
    D1_DATABASE_NAME = os.environ.get('CF_D1_DATABASE', 'dfg_finance_prod')
    
    # Stricter rate limits for production
    RATE_LIMIT_PER_MINUTE = int(os.environ.get('RATE_LIMIT_PER_MINUTE', '120'))


class TestingConfig:
    """Testing configuration settings."""
    
    DEBUG = True
    TESTING = True
    SECRET_KEY = 'test-secret-key'
    
    # Use in-memory database for testing
    D1_DATABASE_NAME = ':memory:'
    
    RATE_LIMIT_PER_MINUTE = 1000  # Relaxed for tests