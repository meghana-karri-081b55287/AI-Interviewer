"""Small helpers shared by the AI Interviewer app."""

import os

import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader


# Load the local .env file once when this module is imported.
load_dotenv()


# Return a secret key from the environment or Streamlit deployment secrets.
def get_key(name):
    value = os.getenv(name)
    if value:
        return value

    # Streamlit secrets are used only when the local environment has no key.
    try:
        value = st.secrets[name]
    except Exception:
        value = None

    if value:
        return value

    raise Exception(
        f"A required API key is missing. Open your .env file, add {name}, "
        "and restart the app."
    )


# Read a PDF from memory and return a safe amount of resume text.
def read_resume(uploaded_file):
    if not uploaded_file.name.lower().endswith(".pdf"):
        raise Exception(
            "That file is not a PDF. Please upload your resume as a .pdf file."
        )

    try:
        reader = PdfReader(uploaded_file)
        if reader.is_encrypted:
            raise Exception("encrypted")
        text = "\n\n".join(page.extract_text() or "" for page in reader.pages)
    except Exception:
        raise Exception(
            "I couldn't open this PDF. It may be damaged or password-protected. "
            "Please try another file."
        )

    text = text.strip()
    if len(text) < 100:
        raise Exception(
            "I couldn't find any text in this PDF. It may be a scanned picture. "
            "Please upload a PDF where you can select and copy the text."
        )

    return text[:6000]


# Collapse whitespace and cut text before it is placed in an instruction.
def clean_one_line(text, max_length):
    clean_text = " ".join(str(text or "").split())
    return clean_text[:max_length]
