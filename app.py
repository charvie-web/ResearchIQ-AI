import streamlit as st
import os

from database import create_database
from paper_manager import process_paper

# --------------------------------
# Initial Setup
# --------------------------------

st.set_page_config(
    page_title="BioInsight AI",
    page_icon="🧬",
    layout="wide"
)

create_database()

# --------------------------------
# UI
# --------------------------------

st.title("🧬 BioInsight AI")
st.subheader("Intelligent Biomedical Literature Explorer")

st.write(
    "Upload one or more biomedical research papers to begin analysis."
)

# --------------------------------
# Upload Section
# --------------------------------

uploaded_files = st.file_uploader(
    "📄 Upload Research Papers (PDF)",
    type=["pdf"],
    accept_multiple_files=True
)

# --------------------------------
# Process Papers
# --------------------------------

if uploaded_files:

    os.makedirs("uploads", exist_ok=True)

    st.success(f"Successfully uploaded {len(uploaded_files)} file(s)!")

    for file in uploaded_files:

        save_path = os.path.join("uploads", file.name)

        with open(save_path, "wb") as f:
            f.write(file.getbuffer())

        st.success(f"✅ {file.name}")

        cleaned_text, sections = process_paper(
            save_path,
            file.name
        )

        st.subheader(f"📄 {file.name}")

        for section_name, section_text in sections.items():

            with st.expander(section_name):

                st.write("\n".join(section_text))