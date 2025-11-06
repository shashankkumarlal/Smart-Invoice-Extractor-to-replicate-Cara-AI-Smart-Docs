import os
import google.generativeai as genai
import openai
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

# Initialize AI clients
try:
    genai.configure(api_key=os.getenv('GEMINI_API_KEY'))
    gemini_model = genai.GenerativeModel('gemini-pro')
    GEMINI_AVAILABLE = True
except:
    GEMINI_AVAILABLE = False

if os.getenv('OPENAI_API_KEY'):
    openai.api_key = os.getenv('OPENAI_API_KEY')
    OPENAI_AVAILABLE = True
else:
    OPENAI_AVAILABLE = False

def extract_with_gemini(text):
    """Extract fields using Google's Gemini API"""
    prompt = f"""Extract the following fields from this invoice text: Invoice No, Vendor, Amount, Date. 
    Return the result as a JSON object with these keys only. If a field is not found, use null as the value.
    
    Example output:
    {{
        "Invoice No": "INV-3456",
        "Vendor": "Shree Steel Co.",
        "Amount": "₹12,450",
        "Date": "01 Nov 2025"
    }}
    
    Invoice text:
    {text}"""
    
    try:
        response = gemini_model.generate_content(prompt)
        result = response.text.strip()
        # Extract JSON from markdown code block if present
        if '```json' in result:
            result = result.split('```json')[1].split('```')[0].strip()
        elif '```' in result:
            result = result.split('```')[1].split('```')[0].strip()
        
        return json.loads(result)
    except Exception as e:
        raise Exception(f"Gemini API error: {str(e)}")

def extract_with_openai(text):
    """Extract fields using OpenAI's GPT API"""
    prompt = f"""Extract the following fields from this invoice text: Invoice No, Vendor, Amount, Date. 
    Return the result as a JSON object with these keys only. If a field is not found, use null as the value.
    
    Example output:
    {{
        "Invoice No": "INV-3456",
        "Vendor": "Shree Steel Co.",
        "Amount": "₹12,450",
        "Date": "01 Nov 2025"
    }}
    
    Invoice text:
    {text}"""
    
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that extracts structured data from invoices."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1
        )
        result = response.choices[0].message.content.strip()
        # Extract JSON from markdown code block if present
        if '```json' in result:
            result = result.split('```json')[1].split('```')[0].strip()
        elif '```' in result:
            result = result.split('```')[1].split('```')[0].strip()
        
        return json.loads(result)
    except Exception as e:
        raise Exception(f"OpenAI API error: {str(e)}")

def extract_fields_with_ai(text):
    """Extract fields using the available AI model (Gemini by default, falls back to OpenAI)"""
    if not text.strip():
        return {
            "Invoice No": None,
            "Vendor": None,
            "Amount": None,
            "Date": None
        }
    
    try:
        if GEMINI_AVAILABLE:
            return extract_with_gemini(text)
        elif OPENAI_AVAILABLE:
            return extract_with_openai(text)
        else:
            raise Exception("No AI API keys found. Please set either GEMINI_API_KEY or OPENAI_API_KEY in .env file.")
    except Exception as e:
        # Fallback to simple regex if AI fails
        return extract_with_regex(text)

def extract_with_regex(text):
    """Fallback method using regex patterns (basic implementation)"""
    import re
    
    # Simple regex patterns (can be expanded)
    invoice_no_patterns = [
        r'(?:invoice|bill)[^\d]*([A-Z0-9-]+)',
        r'inv[^a-z0-9]*([0-9]+)',
    ]
    
    vendor_patterns = [
        r'from\s+([A-Za-z\s\.&]+?)\s*(?:\n|$|\d)',
        r'supplier[^\n]*?([A-Za-z\s\.&]+?)\s*(?:\n|$|\d)',
    ]
    
    amount_patterns = [
        r'total.*?([$€£¥₹]?\s*\d{1,3}(?:[,\.]\d{3})*(?:\.\d{2})?)',
        r'amount.*?([$€£¥₹]?\s*\d{1,3}(?:[,\.]\d{3})*(?:\.\d{2})?)',
    ]
    
    date_patterns = [
        r'(?:date|on)\s*[:\-]?\s*([0-9]{1,2}[\/\-\.][0-9]{1,2}[\/\-\.][0-9]{2,4})',
        r'([0-9]{1,2}(?:st|nd|rd|th)?\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+[0-9]{4})',
    ]
    
    def search_patterns(patterns, text):
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                return match.group(1).strip()
        return None
    
    return {
        "Invoice No": search_patterns(invoice_no_patterns, text),
        "Vendor": search_patterns(vendor_patterns, text),
        "Amount": search_patterns(amount_patterns, text),
        "Date": search_patterns(date_patterns, text)
    }
