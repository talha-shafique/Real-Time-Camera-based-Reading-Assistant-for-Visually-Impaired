import pytesseract

def extract_text(image):
    """Extracts text from a pre-processed image."""
    return pytesseract.image_to_string(image)
