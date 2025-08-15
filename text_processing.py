from textblob import TextBlob

def clean_and_correct(text):
    """Formats and spell-corrects the extracted text."""
    text_stripped = text.strip()
    text_cleaned = ' '.join(text_stripped.split())
    corrected = TextBlob(text_cleaned).correct()
    return str(corrected)
