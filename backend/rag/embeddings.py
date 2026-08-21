from sentence_transformers import SentenceTransformer
from rag.chunker import create_chunks


MODEL_NAME = "all-MiniLM-L6-v2"


def create_embeddings():
    print("Loading embedding model...")

    model = SentenceTransformer(MODEL_NAME)

    chunks = create_chunks()

    texts = [
        chunk["content"]
        for chunk in chunks
    ]

    print("Creating embeddings...")
    embeddings = model.encode(
        texts,
        show_progress_bar=True
    )

    return chunks, embeddings


if __name__ == "__main__":

    chunks, embeddings = create_embeddings()

    print("\n==============================")
    print("Embedding model:", MODEL_NAME)
    print("Total chunks:", len(chunks))
    print("Embedding shape:", embeddings.shape)
    print("First embedding dimensions:", len(embeddings[0]))