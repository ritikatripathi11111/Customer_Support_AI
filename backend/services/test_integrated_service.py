from agents.router import route_query
from services.agent_service import process_query


queries = [
    "My NexaSense is not sending alerts"
]


for query in queries:

    # Intent detection + agent mapping
    routing = route_query(query)

    # RAG + selected agent
    result = process_query(
        query,
        routing["agent"]
    )

    print("\n==============================")
    print("Query :", query)
    print("Intent:", routing["intent"])
    print("Agent :", result["agent"])
    print("Response:", result["response"])

    print("Sources:")

    for source in result["sources"]:
        print("-", source)