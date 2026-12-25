import os
import json
import re
from pathlib import Path

from dotenv import load_dotenv
from google import genai

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check backend/.env")

client = genai.Client(api_key=api_key)


def normalize_text(text):
    text = text.casefold()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def validate_sources(sources, document_pages):
    
    valid_sources = []

    for source in sources:

        document_name = source.get("document")
        page_number = source.get("page")
        evidence = source.get("evidence", "")

        if not isinstance(document_name, str):
            continue

        if not isinstance(page_number, int):
            continue

        if not isinstance(evidence, str) or not evidence.strip():
            continue

        for page in document_pages:

            if (
                page.get("filename") == document_name
                and page["page"] == page_number
            ):

                original_text = normalize_text(page["content"])
                evidence_text = normalize_text(evidence)

                if evidence_text in original_text:

                    valid_sources.append({
                        "document": document_name,
                        "page": page_number,
                        "evidence": evidence,
                        "verified": True
                    })

                break

    return valid_sources

def ask_gemini(document_pages, question):

    document_text = ""

    for page in document_pages:

       document_text += f"""
DOCUMENT NAME: {page.get('filename', 'Uploaded Document')}
PAGE NUMBER: {page['page']}
CONTENT: {page['content']}
"""

    prompt = f"""
You are DocuSense AI.

Answer the question using only the uploaded document.

Return valid JSON in this format:
"sources": [
    {
        "document": "filename.pdf",
        "page": 1,
        "evidence": "Exact supporting text from the document"
    }
]

Rules:

1. Use only the uploaded document.
2. Give the correct page number.
3. Copy evidence exactly from the document.
4. Never invent information.
5. If information is unavailable, say:
   "Information not found in the uploaded document."
6. If information is unavailable, return an empty sources list.
7. Always return the correct document filename for each source.

DOCUMENT:
{document_text}

QUESTION:
{question}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    result = json.loads(response.text)

    verified_sources = validate_sources(
        result.get("sources", []),
        document_pages
    )

    return {
        "answer": result.get("answer", ""),
        "sources": verified_sources
    }