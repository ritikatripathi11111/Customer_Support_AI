from pathlib import Path
import pickle

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


MODEL_NAME = "all-MiniLM-L6-v2"

BASE_DIR = Path(__file__).resolve().parents[2]

VECTOR_STORE_DIR = BASE_DIR / "vector_store"

INDEX_PATH = VECTOR_STORE_DIR / "nexahome.index"
CHUNKS_PATH = VECTOR_STORE_DIR / "chunks.pkl"


class KnowledgeRetriever:

    def __init__(self):

        self.index = faiss.read_index(
            str(INDEX_PATH)
        )

        with open(CHUNKS_PATH, "rb") as file:
            self.documents = pickle.load(file)

        self.model = SentenceTransformer(
            MODEL_NAME
        )

    def search(self, query: str, top_k: int = 3):

        query_embedding = self.model.encode(
            [query]
        )

        query_embedding = np.asarray(
            query_embedding,
            dtype="float32"
        )

        scores, indexes = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for score, index in zip(
            scores[0],
            indexes[0]
        ):

            if index < 0:
                continue

            document = self.documents[index]

            results.append({
                "id": document["id"],
                "source": document["source"],
                "content": document["content"],
                "score": float(score)
            })

        return results


retriever = KnowledgeRetriever()