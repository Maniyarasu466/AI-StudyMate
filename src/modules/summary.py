def generate_summary(pages):
    if not pages:
        return "No text found in the PDF."

    full_text = ""

    for page in pages:
        full_text += page["text"] + "\n"

    summary = full_text[:1500]

    return "PDF Summary:\n\n" + summary