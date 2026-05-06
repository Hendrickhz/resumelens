# Config Class
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key')
    UPLOAD_FOLDER = os.environ.get('UPLOAD_FOLDER', 'uploads')
    MAX_CONTENT_LENGTH = 2 * 1024 * 1024
    GROQ_API_KEY = os.environ.get('GROQ_API_KEY')
    ALLOWED_EXTENSIONS = {'pdf'}
    SQLALCHEMY_DATABASE_URI = 'sqlite:///resumelens.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MAX_RESUME_LENGTH = 12000
    MAX_JOB_DESC_LENGTH = 8000