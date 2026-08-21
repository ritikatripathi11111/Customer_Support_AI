from agents.router import route_query


queries = [
    "I forgot my password",
    "Where is my card?",
    "I want a refund",
    "My payment was declined",
    "My card is not working",
    "How do I activate my card?",
    "I need help with verification"
]


for query in queries:

    result = route_query(query)

    print("\n==============================")
    print("Query :", query)
    print("Intent:", result["intent"])
    print("Agent :", result["agent"])
    print("Response:", result["response"])