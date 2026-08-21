from agents.intent_classifier import predict_intent
from agents.intent_mapping import get_agent_for_intent


def route_query(query: str):

    text = query.lower()

    # =========================
    # NEXAHOME-SPECIFIC ROUTING
    # =========================

    if "refund" in text or "return" in text:
        intent = "nexahome_refund"
        agent = "complaint"

    elif "warranty" in text or "guarantee" in text:
        intent = "nexahome_warranty"
        agent = "product"

    elif any(word in text for word in [
        "delivery",
        "shipping",
        "shipment",
        "order arrive",
        "how long"
    ]):
        intent = "nexahome_order_delivery"
        agent = "order"

    elif any(word in text for word in [
        "price",
        "cost",
        "features",
        "product"
    ]) and any(product in text for product in [
        "nexabulb",
        "nexaplug",
        "nexacam",
        "nexalock",
        "nexasense"
    ]):
        intent = "nexahome_product_information"
        agent = "product"

    elif any(word in text for word in [
        "cannot connect",
        "can't connect",
        "not connecting",
        "not working",
        "offline",
        "not responding",
        "not receiving alerts",
        "alerts",
        "error"
    ]) and any(product in text for product in [
        "nexabulb",
        "nexaplug",
        "nexacam",
        "nexalock",
        "nexasense"
    ]):
        intent = "nexahome_technical_issue"
        agent = "technical"

    else:
        # Banking77 fallback
        intent = predict_intent(query)
        agent = get_agent_for_intent(intent)

    return {
        "intent": intent,
        "agent": agent
    }