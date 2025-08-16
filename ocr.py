# ocr.py
# ------
# OCR module using EasyOCR with fallback to pytesseract
# EasyOCR pip: https://pypi.org/project/easyocr/ (turn0search0)

import pytesseract
import easyocr

# Initialize EasyOCR reader on CPU
reader = easyocr.Reader(['ja'], gpu=False)
# Path to Tesseract executable
pytesseract.pytesseract.tesseract_cmd = r"C:/Program Files/Tesseract-OCR/tesseract.exe"

def ocr_text(image):
    """
    Perform OCR via EasyOCR, fallback to pytesseract.
    :param image: numpy array (grayscale)
    :return: recognized text (str)
    """
    try:
        results = reader.readtext(image)
        text = ' '.join(res[1] for res in results)
        if text.strip():
            return text
    except Exception:
        pass
    return pytesseract.image_to_string(image, lang='jpn')
