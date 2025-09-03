import tempfile
import os
from werkzeug.utils import secure_filename
from app.config import Config

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in Config.ALLOWED_EXTENSIONS

def save_temp_file(file, suffix):
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
    file.save(tmp.name)
    return tmp.name
