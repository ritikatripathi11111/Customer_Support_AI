from pathlib import Path
import pymupdf


# Project root:
# C:\Users\rtktr\Desktop\customer-support-ai
BASE_DIR = Path(__file__).resolve().parents[2]

# Knowledge base:
# C:\Users\rtktr\Desktop\customer-support-ai\knowledge_base
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"


def load_pdf(pdf_path: Path):
    """
    Extract text from a single PDF file.
    """

    document = pymupdf.open(pdf_path)

    pages = []

    for page in document:
        text = page.get_text().strip()

        if text:
            pages.append(text)

    document.close()

    return "\n\n".join(pages)


def load_all_pdfs():
    """
    Load all non-empty PDF files from the knowledge_base folder.
    """

    documents = []

    for pdf_path in sorted(KNOWLEDGE_BASE_DIR.glob("*.pdf")):

        # Ignore empty PDFs
        if pdf_path.stat().st_size == 0:
            continue

        text = load_pdf(pdf_path)

        if text.strip():
            documents.append({
                "source": pdf_path.name,
                "content": text
            })

    return documents


if __name__ == "__main__":

    documents = load_all_pdfs()

    print("Knowledge Base:", KNOWLEDGE_BASE_DIR)
    print("PDFs loaded:", len(documents))

    for document in documents:

        print("\n==============================")
        print("Source:", document["source"])
        print("Characters:", len(document["content"]))
        print("Preview:")
        print(document["content"][:500])