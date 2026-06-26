from pdf_reader import extract_text_from_pdf
from text_processor import clean_text, extract_sections
from database import save_paper


def process_paper(file_path, filename):
    """
    Complete pipeline for processing a research paper.
    """

    # Read PDF
    text = extract_text_from_pdf(file_path)

    # Clean text
    cleaned_text = clean_text(text)

    # Detect sections
    sections = extract_sections(cleaned_text)

    # Save into database
    save_paper(
        filename,
        sections,
        cleaned_text
    )

    return cleaned_text, sections