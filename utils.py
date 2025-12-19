from pypdf import PdfReader

def read_txt(file):
    return file.read().decode("utf-8")

def read_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text() + "\n"
    return text

def extract_text(uploaded_file):
    if uploaded_file.name.lower().endswith(".txt"):
        return read_txt(uploaded_file)
    elif uploaded_file.name.lower().endswith(".pdf"):
        return read_pdf(uploaded_file)
    else:
        raise ValueError("Only PDF and TXT files are supported")

