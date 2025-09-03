import easyocr
from app.config import Config

# INICIA EasyOCR
reader = easyocr.Reader(Config.EASYOCR_LANGUAGES, gpu=Config.EASYOCR_GPU)
