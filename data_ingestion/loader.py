from PyPDF2 import PdfReader
import docx
from pathlib import Path

def load_pdf(path):
    reader = PdfReader(path)
    docs = []
    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            docs.append({
                "text": text,
                "page": i + 1,
                "source": Path(path).name
            })
    return docs

def load_docx(path):
    doc = docx.Document(path)
    full_text = "\n".join([p.text for p in doc.paragraphs])
    return [{
        "text": full_text,
        "page": None,
        "source": Path(path).name
    }]

if __name__ == "__main__":
    pdf_docs = load_pdf("data/sample.pdf")
    print("PDF 第一頁內容：")
    print(pdf_docs[0]["text"][:500])
