# 📄 Smart Invoice Field Extractor

A production-ready Streamlit web application that extracts key fields from invoices and challans using OCR and AI. This mini Cara AI clone can process PDF and image files to extract structured data like invoice numbers, vendor details, amounts, and dates.

## ✨ Features

- **Multi-Format Support**: Process PDF, PNG, and JPG/JPEG files
- **AI-Powered Extraction**: Uses Google's Gemini API (with OpenAI fallback) for accurate field extraction
- **Validation**: Automatically validates required fields and highlights missing information
- **Export**: Download extracted data as JSON for further processing
- **User-Friendly Interface**: Clean, intuitive UI with progress indicators

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Tesseract OCR
- Poppler (for PDF processing)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/smart-invoice-extractor.git
   cd smart-invoice-extractor
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   - Copy `.env.example` to `.env`
   - Add your API keys:
     ```
     GEMINI_API_KEY=your_gemini_api_key_here
     OPENAI_API_KEY=your_openai_api_key_here
     ```

4. **Install Tesseract OCR**
   - Windows: Download from [UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki)
   - macOS: `brew install tesseract`
   - Linux: `sudo apt install tesseract-ocr`

5. **Install Poppler** (for PDF processing)
   - Windows: Download from [Poppler for Windows](https://github.com/oschwartz10612/poppler-windows/releases/)
   - macOS: `brew install poppler`
   - Linux: `sudo apt install poppler-utils`

### Running the Application

```bash
streamlit run app.py
```

Then open your browser to `http://localhost:8501`

## 🛠️ Project Structure

```
smart-invoice-extractor/
├── app.py                # Main Streamlit application
├── requirements.txt      # Python dependencies
├── .env.example         # Template for environment variables
├── .env                 # Your environment variables (not version controlled)
├── README.md            # This file
├── data/                # Directory for storing extracted data (auto-created)
└── utils/
    ├── ocr_utils.py     # OCR text extraction logic
    ├── ai_parser.py     # AI-based field extraction
    └── validator.py     # Field validation logic
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory with the following variables:

```
# Required
GEMINI_API_KEY=your_gemini_api_key_here
OPENAI_API_KEY=your_openai_api_key_here

# Optional
TESSERACT_CMD=/path/to/tesseract  # Only needed if Tesseract is not in PATH
DEBUG=False                       # Enable debug mode
```

## 🤖 How It Works

1. **Text Extraction**: The app uses Tesseract OCR to extract text from uploaded documents
2. **AI Processing**: The extracted text is sent to an AI model (Gemini or GPT) to identify and extract structured fields
3. **Validation**: The system validates the extracted data and highlights any missing or invalid fields
4. **Export**: Users can download the extracted data as a JSON file

## 🌟 Features in Detail

### Supported File Types
- PDF (scanned or digital)
- Images (PNG, JPG, JPEG)

### Extracted Fields
- Invoice Number
- Vendor Name
- Invoice Amount
- Invoice Date

### AI Models
1. **Primary**: Google's Gemini API
2. **Fallback**: OpenAI's GPT-4
3. **Backup**: Regex-based extraction (if AI services are unavailable)

## 📦 Dependencies

- `streamlit` - Web application framework
- `pytesseract` - OCR processing
- `pdf2image` - PDF to image conversion
- `Pillow` - Image processing
- `google-generativeai` - Google's Gemini AI API
- `openai` - OpenAI's GPT API
- `python-dotenv` - Environment variable management

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with ❤️ using Streamlit
- Uses Tesseract OCR for text extraction
- Powered by Google Gemini and OpenAI for intelligent field extraction

---

<div align="center">
  Made with 💖 by Your Name
</div>
