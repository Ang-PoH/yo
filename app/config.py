import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    HOST = os.getenv("FLASK_HOST", "0.0.0.0")
    PORT = int(os.getenv("FLASK_PORT", 5000))
    DEBUG = os.getenv("DEBUG", "True") == "True"
    POPPLER_PATH = os.getenv("POPLER_PATH")
    ALLOWED_EXTENSIONS = set(os.getenv("ALLOWED_EXTENSIONS", "png,jpg,jpeg,pdf,txt,docx").split(","))
    EASYOCR_LANGUAGES = os.getenv("EASYOCR_LANGUAGES", "es,en").split(",")
    EASYOCR_GPU = os.getenv("EASYOCR_GPU", "False") == "True"
    UPLOAD_ENDPOINT = os.getenv("UPLOAD_ENDPOINT", "/upload")
