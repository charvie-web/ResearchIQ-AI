import fitz  # PyMuPDF


def extract_text_from_pdf(pdf_path):
    """
    Reads every page from a PDF and returns the complete text.
    """

    document = fitz.open(pdf_path)

    full_text = ""

    for page in document:
        full_text += page.get_text()

    document.close()

    return full_text
