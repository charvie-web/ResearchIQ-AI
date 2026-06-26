import streamlit as st
import os

from pdf_reader import extract_text_from_pdf
from text_processor import clean_text, extract_sections
from database import create_database, save_paper

# -----------------------------
# Configure Page
# -----------------------------
st.set_page_config(
    page_title="BioInsight AI",
    page_icon="🧬",
    layout="wide"
)

# Create database
create_database()

# -----------------------------
# UI
# -----------------------------
st.title("🧬 BioInsight AI")
st.subheader("Intelligent Biomedical Literature Explorer")

st.write("""
Upload one or more biomedical research papers to begin analysis.
""")

# -----------------------------
# Upload PDFs
# -----------------------------
uploaded_files = st.file_uploader(
    "📄 Upload Research Papers (PDF)",
    type=["pdf"],
    accept_multiple_files=True
)

# -----------------------------
# Process Uploaded Files
# -----------------------------
if uploaded_files:

    st.success(f"Successfully uploaded {len(uploaded_files)} file(s)!")

    os.makedirs("uploads", exist_ok=True)

    for file in uploaded_files:

        save_path = os.path.join("uploads", file.name)

        with open(save_path, "wb") as f:
            f.write(file.getbuffer())

        st.write(f"✅ {file.name}")

        # Extract text
        text = extract_text_from_pdf(save_path)

        # Clean text
        text = clean_text(text)

        # Detect sections
        sections = extract_sections(text)

        save_paper(
            file.name,
            sections,
            text
        )

        st.subheader(f"Sections detected in {file.name}")

        for section_name, section_text in sections.items():

            with st.expander(section_name):

                st.write("\n".join(section_text))