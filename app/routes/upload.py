from flask import Blueprint, request, jsonify
from app.utils.files import allowed_file, save_temp_file
from app.ocr.processing import preprocess_image_cv2, extract_text_with_structure
from app.config import Config
from pdf2image import convert_from_path
import docx2txt
import numpy as np
import os
from werkzeug.utils import secure_filename

upload_bp = Blueprint("upload_bp", __name__)

upload_bp.route(Config.UPLOAD_ENDPOINT, methods=["POST"])(lambda: upload_file())
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "No se encontró el archivo en form-data"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "Nombre de archivo inválido"}), 400

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file_ext = filename.rsplit(".", 1)[1].lower()
        extracted_text = ""

        try:
            # IMÁGENES
            if file_ext in ["png", "jpg", "jpeg"]:
                image = preprocess_image_cv2(file.stream)
                extracted_text = extract_text_with_structure(image)

            # PDF
            elif file_ext == "pdf":
                tmp_pdf = save_temp_file(file, ".pdf")
                pages = convert_from_path(tmp_pdf, 300, poppler_path=Config.POPPLER_PATH)
                text_pages = []
                for page in pages:
                    img_array = np.array(page.convert("RGB"))
                    text_pages.append(extract_text_with_structure(img_array))
                extracted_text = "\n".join(text_pages)
                os.remove(tmp_pdf)

            # TXT
            elif file_ext == "txt":
                extracted_text = file.read().decode("utf-8", errors="ignore")

            # DOCX
            elif file_ext == "docx":
                tmp_docx = save_temp_file(file, ".docx")
                extracted_text = docx2txt.process(tmp_docx)
                os.remove(tmp_docx)

            else:
                return jsonify({"error": "Formato de archivo no soportado"}), 400

        except Exception as e:
            return jsonify({"error": f"Error procesando archivo: {str(e)}"}), 500

        return jsonify({"filename": filename, "content": extracted_text.splitlines()}), 200

    return jsonify({"error": "Archivo no permitido"}), 400
