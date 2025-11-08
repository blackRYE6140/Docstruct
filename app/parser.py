import pdfplumber
import re

import re

def extract_fields(text):
    def safe_search(pattern, text, default=""):
        match = re.search(pattern, text, re.IGNORECASE)
        return match.group(1).strip() if match else default

    return {
        "client": safe_search(r"Client\s*[:\-]\s*(.+)", text),
        "date": safe_search(r"Date\s*[:\-]\s*(\d{2}/\d{2}/\d{4})", text),
        "facture": safe_search(r"Facture\s*#\s*(\d+)", text),
        "total": safe_search(r"Total\s*[:\-]\s*(\d+\.\d{2})", text)
    }


def parse_pdf(path):
    with pdfplumber.open(path) as pdf:
        text = "\n".join(page.extract_text() for page in pdf.pages if page.extract_text())
    return extract_fields(text)
