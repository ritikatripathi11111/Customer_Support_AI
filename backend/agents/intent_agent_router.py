from agents.intent_classifier import predict_intent
from agents.intent_mapping import get_agent_for_intent


def route_with_intent(query: str):

    # Step 1: Detect Banking77 intent
    intent = predict_intent(query)

    # Step 2: Map intent to our project agent
    agent = get_agent_for_intent(intent)

    return {
        "query": query,
        "intent": intent,
        "agent": agent
    }


if __name__ == "__main__":

    test_queries = [
        "I forgot my password",
        "Where is my card?",
        "I want a refund",
        "My payment was declined",
        "My card is not working",
        "I need help with verification",
        "How do I activate my card?"
    ]

    for query in test_queries:

        result = route_with_intent(query)

        print("\n------------------------------")
        print("Query :", result["query"])
        print("Intent:", result["intent"])
        print("Agent :", result["agent"])