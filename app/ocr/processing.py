import cv2
import numpy as np
from app.ocr.reader import reader

def preprocess_image_cv2(file_stream):
    "PROCESAR IMAGEN PARA MEJORAR EL OCR"""
    file_bytes = np.frombuffer(file_stream.read(), np.uint8)
    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    binary = cv2.adaptiveThreshold(
        blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 11, 2
    )
    return binary

def extract_text_with_structure(image):
    "EXTRAE EL TEXTO MEDIANTE OCR"
    results = reader.readtext(image, detail=1)
    lines = []
    current_line = []
    current_y = None

    for bbox, text, _ in results:
        (top_left, _, bottom_right, _) = bbox
        y_center = (top_left[1] + bottom_right[1]) / 2

        if current_y is None or abs(y_center - current_y) > 10:
            if current_line:
                lines.append(" ".join(current_line))
            current_line = [text]
            current_y = y_center
        else:
            current_line.append(text)

    if current_line:
        lines.append(" ".join(current_line))

    return "\n".join(lines)
