import subprocess

def speak(text):
    """Converts text to speech using Mimic3."""
    text_bytes = bytes(text, 'utf-8')
    try:
        subprocess.run(["mimic3", "--interactive", "--voice", "en_US/cmu-arctic_low", "--speaker", "aew"], input=text_bytes, check=True)
    except FileNotFoundError:
        print("Error: 'mimic3' command not found.")
        print("Please ensure Mimic3 is installed and in your system's PATH.")
    except subprocess.CalledProcessError as e:
        print(f"Error during Mimic3 execution: {e}")
