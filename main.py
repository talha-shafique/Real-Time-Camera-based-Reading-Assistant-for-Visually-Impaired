import cv2
from preprocessing import run as run_preprocessing
from ocr import extract_text
from text_processing import clean_and_correct
from tts import speak

def main():
    # 1. Image Acquisition
    image_path = "image.jpg"  # Consider making this a command-line argument
    img = cv2.imread(image_path)

    if img is None:
        print(f"Error: Could not read image from {image_path}")
        return

    # 2. Pre-processing
    print("Starting image preprocessing...")
    preprocessed_image = run_preprocessing(img)
    cv2.imwrite('preprocessed_output.jpg', preprocessed_image) # Save intermediate result
    print("Image preprocessing complete.")

    # 3. OCR
    print("Extracting text...")
    extracted_text = extract_text(preprocessed_image)
    print("Text extraction complete.")

    # 4. Text Processing
    print("Cleaning and correcting text...")
    corrected_text = clean_and_correct(extracted_text)
    print("Corrected Text:
", corrected_text)
    
    with open('final_text.txt', 'w') as f:
        f.write(corrected_text)
    print("Text processing complete. Final text saved to final_text.txt")

    # 5. Text-to-Speech
    print("Starting text-to-speech...")
    speak(corrected_text)
    print("Text-to-speech complete.")

if __name__ == "__main__":
    main()
