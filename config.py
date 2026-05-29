import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'change-me-in-production')

    # Database URI — set via environment variable
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'mysql+pymysql://root:Tohid%40123@localhost:3306/bloodbridge'
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Mail settings 
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = 'your_email@gmail.com'
    MAIL_PASSWORD = 'your_email_password'

    # Admin email
    ADMINS = ['your-email@example.com']

    # Blood types
    BLOOD_TYPES = ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']

    # Donation eligibility period (in days)
    DONATION_ELIGIBILITY_DAYS = 56

    # Emergency request priority levels
    PRIORITY_LEVELS = {
        'CRITICAL': 1,
        'HIGH': 2,
        'MEDIUM': 3,
        'LOW': 4
    }
