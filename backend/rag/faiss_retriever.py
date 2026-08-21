from pathlib import Path
import pickle
import re

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


MODEL_NAME = "all-MiniLM-L6-v2"

BASE_DIR = Path(__file__).resolve().parents[2]

VECTOR_STORE_DIR = BASE_DIR / "vector_store"

INDEX_PATH = VECTOR_STORE_DIR / "nexahome.index"
CHUNKS_PATH = VECTOR_STORE_DIR / "chunks.pkl"


class FAISSRetriever:

    def __init__(self):

        print("Loading FAISS index...")

        self.index = faiss.read_index(
            str(INDEX_PATH)
        )

        print("Loading chunks...")

        with open(CHUNKS_PATH, "rb") as file:
            self.chunks = pickle.load(file)

        print("Loading embedding model...")

        self.model = SentenceTransformer(
            MODEL_NAME
        )

        # Known NexaHome products
        self.products = [
            "NexaBulb Pro",
            "NexaPlug Mini",
            "NexaCam 360",
            "NexaLock Secure",
            "NexaSense"
        ]

    # ==========================================
    # Normalize text
    # ==========================================

    def _normalize_text(self, text):

        text = text.lower()

        text = re.sub(
            r"[^a-z0-9\s]",
            " ",
            text
        )

        text = re.sub(
            r"\s+",
            " ",
            text
        ).strip()

        return text

    # ==========================================
    # Detect product mentioned in query
    # ==========================================

    def _detect_product(self, query):

        query_lower = query.lower()

        for product in self.products:

            if product.lower() in query_lower:
                return product.lower()

        return None

    # ==========================================
    # Calculate keyword relevance
    # ==========================================

    def _keyword_score(self, query, content):

        query_words = set(
            self._normalize_text(query).split()
        )

        content_words = set(
            self._normalize_text(content).split()
        )

        if not query_words:
            return 0.0

        common_words = query_words.intersection(
            content_words
        )

        return len(common_words) / len(query_words)

    # ==========================================
    # Search
    # ==========================================

    def search(self, query: str, top_k: int = 3):

        # Retrieve more candidates first.
        # Then rerank them.
        candidate_k = max(top_k * 4, 10)

        query_embedding = self.model.encode(
            [query],
            normalize_embeddings=True
        )

        query_embedding = np.asarray(
            query_embedding,
            dtype="float32"
        )

        scores, indexes = self.index.search(
            query_embedding,
            candidate_k
        )

        candidates = []

        product = self._detect_product(query)

        for rank, (score, index) in enumerate(
            zip(scores[0], indexes[0])
        ):

            if index < 0:
                continue

            chunk = self.chunks[index]

            content = chunk["content"]

            content_lower = content.lower()

            # ======================================
            # Semantic rank score
            # ======================================
            #
            # We use rank instead of assuming whether
            # FAISS score is IP or L2.
            #
            semantic_rank_score = 1.0 / (rank + 1)

            # ======================================
            # Keyword relevance
            # ======================================

            keyword_score = self._keyword_score(
                query,
                content
            )

            # ======================================
            # Product relevance
            # ======================================

            product_score = 0.0

            if product:

                if product in content_lower:
                    product_score = 1.0

            # ======================================
            # Final relevance score
            # ======================================

            final_score = (
                0.45 * semantic_rank_score
                + 0.30 * keyword_score
                + 0.25 * product_score
            )

            candidates.append({
                "id": chunk["id"],
                "source": chunk["source"],
                "content": content,
                "score": float(final_score)
            })

        # ==========================================
        # Sort by final relevance
        # ==========================================

        candidates.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        # ==========================================
        # Remove duplicate chunks
        # ==========================================

        results = []

        seen = set()

        for candidate in candidates:

            chunk_id = candidate["id"]

            if chunk_id in seen:
                continue

            seen.add(chunk_id)

            results.append(candidate)

            if len(results) >= top_k:
                break

        return results


retriever = FAISSRetriever()


if __name__ == "__main__":

    queries = [
        "How much does the NexaCam cost?",
        "How long can I request a refund?",
        "How many days does delivery take?",
        "What is the warranty for NexaLock?",
        "My smart bulb cannot connect",
        "My NexaSense is not sending alerts",
        "What is the warranty period of NexaSense?"
    ]

    for query in queries:

        print("\n==============================")
        print("Query:", query)

        results = retriever.search(
            query,
            top_k=3
        )

        for result in results:

            print("\nSource:", result["source"])
            print(
                "Score:",
                round(result["score"], 3)
            )

            print(
                "Content:",
                result["content"][:500]
            )