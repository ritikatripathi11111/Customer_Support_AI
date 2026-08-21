from pathlib import Path
import pickle

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

from rag.chunker import create_chunks


MODEL_NAME = "all-MiniLM-L6-v2"

BASE_DIR = Path(__file__).resolve().parents[2]

VECTOR_STORE_DIR = BASE_DIR / "vector_store"

INDEX_PATH = VECTOR_STORE_DIR / "nexahome.index"
CHUNKS_PATH = VECTOR_STORE_DIR / "chunks.pkl"


def build_vector_store():

    print("Loading embedding model...")

    model = SentenceTransformer(MODEL_NAME)

    print("Loading chunks...")

    chunks = create_chunks()

    texts = [
        chunk["content"]
        for chunk in chunks
    ]

    print("Creating embeddings...")

    embeddings = model.encode(
        texts,
        show_progress_bar=True,
         normalize_embeddings=True
    )

    embeddings = np.asarray(
        embeddings,
        dtype="float32"
    )

    dimension = embeddings.shape[1]

    print("Creating FAISS index...")

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    VECTOR_STORE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    faiss.write_index(
        index,
        str(INDEX_PATH)
    )

    with open(CHUNKS_PATH, "wb") as file:
        pickle.dump(chunks, file)

    print("\n==============================")
    print("Vector store created successfully.")
    print("Total chunks:", len(chunks))
    print("Embedding dimension:", dimension)
    print("FAISS vectors:", index.ntotal)
    print("Index:", INDEX_PATH)
    print("Chunks:", CHUNKS_PATH)


if __name__ == "__main__":
    build_vector_store()