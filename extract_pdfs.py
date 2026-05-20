import os
from pypdf import PdfReader

def extract_pdf_to_txt(pdf_filename, txt_filename):
    print(f"Extracting {pdf_filename} to {txt_filename}...")
    try:
        reader = PdfReader(pdf_filename)
        with open(txt_filename, 'w', encoding='utf-8') as f:
            for page_num, page in enumerate(reader.pages):
                text = page.extract_text()
                if text:
                    # Add a clear separator for pages to help with context
                    f.write(f"\n--- SAYFA {page_num + 1} ---\n\n")
                    f.write(text)
        print(f"Successfully extracted {pdf_filename}")
    except Exception as e:
        print(f"Error extracting {pdf_filename}: {e}")

if __name__ == "__main__":
    extract_pdf_to_txt("TSRS 1.pdf", "TSRS_1_RAW.txt")
    extract_pdf_to_txt("TSRS_2.pdf", "TSRS_2_RAW.txt")
