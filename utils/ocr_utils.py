import pytesseract
from pdf2image import convert_from_bytes
from PIL import Image
import io
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Set Tesseract path from environment variable or use default
tesseract_cmd = os.getenv('TESSERACT_CMD')
if tesseract_cmd:
    pytesseract.pytesseract.tesseract_cmd = tesseract_cmd
else:
    # Try default Windows path if not set in environment
    DEFAULT_TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    if os.path.exists(DEFAULT_TESSERACT_PATH):
        pytesseract.pytesseract.tesseract_cmd = DEFAULT_TESSERACT_PATH

# Set Poppler path for pdf2image
POPPLER_PATH = r"C:\Users\shash\Downloads\Release-25.07.0-0\bin"
os.environ['PATH'] = f"{POPPLER_PATH};{os.environ['PATH']}"

def extract_text_from_pdf(pdf_file):
    """Extract text from PDF file"""
    try:
        # Set Poppler path explicitly
        poppler_path = r"C:\Users\shash\Downloads\Release-25.07.0-0\bin"
        
        # Convert PDF to images with explicit Poppler path
        images = convert_from_bytes(
            pdf_file.read(),
            poppler_path=poppler_path
        )
        
        # Extract text from each page
        text = ""
        for i, image in enumerate(images):
            text += f"\n--- Page {i+1} ---\n"
            text += pytesseract.image_to_string(image)
            
        return text.strip()
    except Exception as e:
        raise Exception(f"Error extracting text from PDF: {str(e)}")

def extract_text_from_image(image_file):
    """Extract text from image file (PNG, JPG, JPEG)"""
    try:
        image = Image.open(io.BytesIO(image_file.read()))
        return pytesseract.image_to_string(image)
    except Exception as e:
        raise Exception(f"Error extracting text from image: {str(e)}")

def extract_text_from_file(uploaded_file):
    """Extract text from uploaded file (PDF or image)"""
    file_extension = uploaded_file.name.split('.')[-1].lower()
    
    try:
        if file_extension == 'pdf':
            return extract_text_from_pdf(uploaded_file)
        elif file_extension in ['png', 'jpg', 'jpeg']:
            return extract_text_from_image(uploaded_file)
        else:
            raise ValueError("Unsupported file format. Please upload a PDF or image file.")
    except Exception as e:
        raise Exception(f"Error processing file: {str(e)}")
