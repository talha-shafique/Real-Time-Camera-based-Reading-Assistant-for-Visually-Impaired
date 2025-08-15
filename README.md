# [Real-Time Camera-based Reading Assistant](https://github.com/talha-shafique/Real-Time-Camera-based-Reading-Assistant-for-Visually-Impaired)

This project is a real-time, camera-based reading assistant designed to help visually impaired individuals by converting printed text into audible speech. The system captures an image, processes it through a multi-stage computer vision pipeline to enhance quality and extract text, and then synthesizes the text into speech.

This was developed as a Final Year Project for a Bachelor of Engineering program.

## Features

- **Image Acquisition**: Captures images for processing.
- **Advanced Image Pre-processing**: A pipeline of techniques to improve image quality for better text recognition.
- **Accurate Text Extraction**: Utilizes Tesseract OCR for robust text detection.
- **Text Correction**: Automatically corrects spelling mistakes in the recognized text.
- **Speech Synthesis**: Converts the final, corrected text into clear, audible speech.

## Pipeline Workflow

The project is structured as a modular pipeline, where each major step of the process is handled by a dedicated module. The main `main.py` script orchestrates the flow of data through the pipeline.

<p align="center">                                                                                                           
<img src="assets/pipeline.png" alt="Project Pipeline" width="400"/>                                                       
</p> 

The stages of the pipeline are as follows:

1.  **Image Acquisition**: An image containing text is captured and loaded into the system.
2.  **Image Pre-processing (using OpenCV)**: The raw image is passed through a series of enhancement filters to prepare it for OCR. The sub-processes are:
    -   Adjust Contrast & Brightness
    -   Denoise
    -   Binarize
    -   De-skew
    -   Fill Contours
3.  **Text Extraction (using Tesseract OCR)**: The clean, pre-processed image is fed into the Tesseract engine, which recognizes and extracts the text.
4.  **Text Post-processing**: The extracted text is refined.
    -   **Format & Clean Text**: Removes unnecessary spaces and formatting.
    -   **Correct Spelling (using TextBlob)**: Fixes any spelling errors.
5.  **Speech Synthesis (using Mimic3)**: The final, clean text is converted into natural-sounding speech.

## Technologies Used

- **Language**: Python 3
- **Core Libraries**:
  - **OpenCV**: For the entire image pre-processing pipeline.
  - **Pytesseract**: For the core OCR engine.
  - **TextBlob**: For spelling correction and text processing.
  - **Mimic3**: For high-quality, natural text-to-speech synthesis.
  - **NumPy**: For numerical operations and image manipulation.
  - **Deskew**: For correcting the orientation of the text in the image.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/talha-shafique/Real-Time-Camera-based-Reading-Assistant-for-Visually-Impaired.git
    cd Real-Time-Camera-based-Reading-Assistant-for-Visually-Impaired
    ```

2.  **System Dependencies:**
    - **Tesseract OCR**: This project requires Tesseract to be installed on your system. You can find installation instructions for your OS [here](https://github.com/tesseract-ocr/tesseract#installing-tesseract). Make sure to add Tesseract to your system's PATH.

3.  **Create a Virtual Environment (Recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```

4.  **Install Python Packages:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  Place the image you want to process in the root directory of the project and name it `image.jpg`.
2.  Run the main pipeline script from your terminal:
    ```bash
    python main.py
    ```
3.  The script will print the corrected text to the console, save it to `final_text.txt`, and generate the spoken audio. An intermediate `preprocessed_output.jpg` will also be saved for inspection.

## Project Structure

```
.
├── main.py                 # Main script to run the pipeline
├── preprocessing.py        # Image pre-processing functions
├── ocr.py                  # OCR function
├── text_processing.py      # Text cleaning and correction functions
├── tts.py                  # Text-to-speech function
├── requirements.txt        # Project dependencies
├── README.md               # This file
└── assets/
    └── pipeline.png        # Diagram of the project pipeline
```

## Future Work

- Enhance OCR accuracy with more advanced deep learning models.
- Add support for real-time video stream processing instead of static images.
- Integrate a GUI for a more user-friendly experience.
- Expand voice customization options in the TTS module.

