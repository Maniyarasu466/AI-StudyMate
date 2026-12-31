import pymupdf


def extract_text_from_pdf(pdf_file):
    pages = []

    pdf = pymupdf.open(
        stream=pdf_file.read(),
        filetype="pdf"
    )

    for page_number, page in enumerate(pdf, start=1):
        text = page.get_text()

        if text.strip():
            pages.append({
                "page": page_number,
                "text": text
            })

    pdf.close()
    return pages