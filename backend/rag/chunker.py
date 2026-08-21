from rag.pdf_loader import load_all_pdfs


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 100):
    """
    Split text into overlapping word-based chunks.
    """

    words = text.split()

    chunks = []
    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        if end >= len(words):
            break

        start = end - overlap

    return chunks


def create_chunks():

    documents = load_all_pdfs()

    all_chunks = []

    for document in documents:

        chunks = chunk_text(
            document["content"],
            chunk_size=200,
            overlap=40
        )

        for index, chunk in enumerate(chunks):

            all_chunks.append({
                "id": f"{document['source']}_{index}",
                "source": document["source"],
                "content": chunk
            })

    return all_chunks


if __name__ == "__main__":

    chunks = create_chunks()

    print("Total chunks:", len(chunks))

    for chunk in chunks[:10]:

        print("\n==============================")
        print("ID:", chunk["id"])
        print("Source:", chunk["source"])
        print("Content:")
        print(chunk["content"][:500])