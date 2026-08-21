from rag.retriever import retriever


queries = [
    "I forgot my password",
    "Where is my card?",
    "I want a refund",
    "How many days does delivery take?",
    "What is the warranty for NexaLock?",
    "My smart bulb cannot connect",
]


for query in queries:

    print("\n==============================")
    print("Query:", query)

    results = retriever.search(
        query,
        top_k=3
    )

    for result in results:

        print("Source:", result["source"])
        print("Score:", round(result["score"], 3))
        print("Content:", result["content"])