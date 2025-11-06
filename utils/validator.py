import re
from datetime import datetime

def validate_invoice_number(invoice_no):
    """Validate invoice number format"""
    if not invoice_no:
        return "Invoice number is missing"
    return None

def validate_vendor(vendor):
    """Validate vendor name"""
    if not vendor or len(vendor.strip()) < 2:
        return "Vendor name is missing or too short"
    return None

def validate_amount(amount):
    """Validate amount format"""
    if not amount:
        return "Amount is missing"
    
    # Check if amount contains any digits
    if not any(char.isdigit() for char in str(amount)):
        return "Amount format is invalid"
    
    return None

def validate_date(date_str):
    """Validate date format"""
    if not date_str:
        return "Date is missing"
    
    # Common date formats to try
    date_formats = [
        '%d/%m/%Y', '%d-%m-%Y', '%d.%m.%Y',
        '%Y/%m/%d', '%Y-%m-%d',
        '%d %b %Y', '%d %B %Y',  # 01 Jan 2023, 01 January 2023
        '%b %d, %Y', '%B %d, %Y'  # Jan 01, 2023, January 01, 2023
    ]
    
    for fmt in date_formats:
        try:
            datetime.strptime(str(date_str).strip(), fmt)
            return None  # Valid date found
        except ValueError:
            continue
    
    return "Date format is invalid"

def validate_fields(extracted_data):
    """Validate all extracted fields and return list of errors"""
    if not extracted_data:
        return ["No data was extracted from the document"]
    
    errors = []
    
    # Validate each field
    invoice_no_error = validate_invoice_number(extracted_data.get('Invoice No'))
    if invoice_no_error:
        errors.append(f"Invoice No: {invoice_no_error}")
    
    vendor_error = validate_vendor(extracted_data.get('Vendor'))
    if vendor_error:
        errors.append(f"Vendor: {vendor_error}")
    
    amount_error = validate_amount(extracted_data.get('Amount'))
    if amount_error:
        errors.append(f"Amount: {amount_error}")
    
    date_error = validate_date(extracted_data.get('Date'))
    if date_error:
        errors.append(f"Date: {date_error}")
    
    return errors
