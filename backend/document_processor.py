import fitz

def extract_text_from_pdf(file_content):

    pdf = fitz.open(stream=file_content, filetype="pdf")

    extracted_pages = []

    for page_number, page in enumerate(pdf, start=1):

        text = page.get_text()

        extracted_pages.append({
            "page": page_number,
            "content": text
        })

    pdf.close()

    return extracted_pages