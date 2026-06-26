import re


def clean_text(text):
    """
    Clean extracted text from PDF.
    """

    # Remove multiple blank lines
    text = re.sub(r"\n\s*\n", "\n", text)

    # Replace multiple spaces with one space
    text = re.sub(r"[ ]+", " ", text)

    # Remove strange characters
    text = text.replace("�", "")

    # Replace tabs with spaces
    text = text.replace("\t", " ")

    # Remove leading/trailing spaces
    text = text.strip()

    return text


def extract_sections(text):
    """
    Detect common research paper sections.
    """

    patterns = {
        "Abstract": r"^\s*(Abstract)\s*$",
        "Introduction": r"^\s*(\d+\.\s*)?(Introduction)\s*$",
        "Methods": r"^\s*(\d+\.\s*)?(Materials and Methods|Methods|Experimental Procedures)\s*$",
        "Results": r"^\s*(\d+\.\s*)?(Results)\s*$",
        "Discussion": r"^\s*(\d+\.\s*)?(Discussion)\s*$",
        "Conclusion": r"^\s*(\d+\.\s*)?(Conclusion|Conclusions)\s*$",
        "References": r"^\s*(References)\s*$"
    }

    sections = {}
    current_section = "Beginning"
    sections[current_section] = []

    for line in text.split("\n"):

        line = line.strip()

        found = False

        for section, pattern in patterns.items():

            if re.match(pattern, line, re.IGNORECASE):

                current_section = section

                if current_section not in sections:
                    sections[current_section] = []

                found = True
                break

        if not found:
            sections[current_section].append(line)

    return sections