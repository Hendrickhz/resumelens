# app/parser.py
import re

import pdfplumber


def extract_text_from_pdf(filepath):
    try:
        with pdfplumber.open(filepath) as pdf:
            text = ''
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + '\n'

        if not text.strip():
            return None, "We couldn't read your PDF. Please make sure it's not a scanned image."

        # clean up excessive whitespace
        text = re.sub(r'\n{3,}', '\n\n', text)
        text = re.sub(r' {2,}', ' ', text)

        return text.strip(), None
    except Exception as e:
        return None, "Something went wrong reading your PDF. Please try again."