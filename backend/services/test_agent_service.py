from agents.router import route_query
from services.agent_service import process_query


queries = [
    "I forgot my password",
    "Where is my order?",
    "I want a refund",
    "My payment failed",
    "The application is showing an error"
]


for query in queries:

    routed = route_query(query)

    result = process_query(
        query,
        routed["agent"]
    )

    print("\n==============================")
    print("Query:", query)
    print("Agent:", result["agent"])
    print("Response:", result["response"])
    print("Sources:")

    for source in result["sources"]:
        print("-", source)