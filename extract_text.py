import pdfplumber
import sys
import os

def extract_text_from_pdf(pdf_path):
    text_pages = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                text_pages.append(text)

    return "\n\n".join(text_pages)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_text.py <pdf_file>")
        sys.exit(1)

    pdf_file = sys.argv[1]

    if not os.path.exists(pdf_file):
        print("File not found:", pdf_file)
        sys.exit(1)

    extracted_text = extract_text_from_pdf(pdf_file)

    output_file = pdf_file.replace(".pdf", "_extracted.txt")
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(extracted_text)

    print("Text extracted successfully!")
    print("Saved to:", output_file)
    print("\n--- Preview ---\n")
    print(extracted_text[:500])
