import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'super-secret-key-for-restaurant-management')
    # Using SQLite for development. Can be easily changed to MySQL in production.
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///' + os.path.join(BASE_DIR, 'restaurant.db'))
    SQLALCHEMY_TRACK_MODIFICATIONS = False
