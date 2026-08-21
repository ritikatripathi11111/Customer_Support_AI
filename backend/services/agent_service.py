import os

from dotenv import load_dotenv
from google import genai

from rag.faiss_retriever import retriever


# ==========================================
# ENVIRONMENT
# ==========================================

load_dotenv("../.env")


# ==========================================
# GEMINI CLIENT
# ==========================================

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is not set in .env")

client = genai.Client(
    api_key=api_key
)

MODEL_NAME = "gemini-3.6-flash"


# ==========================================
# HUMAN SUPPORT DETECTION
# ==========================================

def is_human_support_request(query: str) -> bool:

    query_lower = query.lower()

    human_phrases = [
        "human support",
        "human agent",
        "support representative",
        "support agent",
        "talk to a human",
        "speak to a human",
        "talk to someone",
        "speak to someone",
        "human assistance",
        "real person",
        "customer representative",
        "customer support representative",
        "escalate",
        "escalation",
    ]

    return any(
        phrase in query_lower
        for phrase in human_phrases
    )


# ==========================================
# LOCAL FALLBACK
# ==========================================

def generate_fallback_response(
    query: str,
    results: list
) -> str:

    query_lower = query.lower()

    # ------------------------------------------
    # No knowledge available
    # ------------------------------------------

    if not results:

        return (
            "I could not find enough information in the "
            "NexaHome knowledge base to answer your question. "
            "Please contact NexaHome Customer Support for assistance."
        )

    # ------------------------------------------
    # PRODUCT WARRANTY
    # ------------------------------------------

    if "warranty" in query_lower or "guarantee" in query_lower:

        if "nexasense" in query_lower:
            return "NexaSense has a 1-year warranty."

        if "nexacam" in query_lower:
            return "NexaCam 360 has a 2-year warranty."

        if "nexalock" in query_lower:
            return "NexaLock Secure has a 2-year warranty."

        if "nexabulb" in query_lower:
            return "NexaBulb Pro has a 1-year warranty."

        if "nexaplug" in query_lower:
            return "NexaPlug Mini has a 1-year warranty."

        return (
            "NexaHome provides limited warranty coverage for "
            "eligible products. Please provide the product name "
            "so I can provide the applicable warranty period."
        )

    # ------------------------------------------
    # DELIVERY
    # ------------------------------------------

    if (
        "delivery" in query_lower
        or "shipping" in query_lower
        or "shipment" in query_lower
        or "order arrive" in query_lower
    ):

        return (
            "NexaHome standard delivery generally takes "
            "3–7 business days after the order has been "
            "processed and dispatched."
        )

    # ------------------------------------------
    # REFUND / RETURN
    # ------------------------------------------

    if (
        "refund" in query_lower
        or "return" in query_lower
    ):

        return (
            "Eligible NexaHome refund requests should generally "
            "be submitted within 7 days of delivery. Please provide "
            "your Order ID, product name, and reason for the refund."
        )

    # ------------------------------------------
    # PRODUCT PRICE
    # ------------------------------------------

    if (
        "price" in query_lower
        or "cost" in query_lower
    ):

        if "nexasense" in query_lower:
            return "NexaSense costs ₹1,799."

        if "nexacam" in query_lower:
            return "NexaCam 360 costs ₹3,999."

        if "nexalock" in query_lower:
            return "NexaLock Secure costs ₹7,999."

        if "nexabulb" in query_lower:
            return "Please provide the specific NexaBulb model so I can provide the applicable price."

        if "nexaplug" in query_lower:
            return "Please provide the specific NexaPlug model so I can provide the applicable price."

    # ------------------------------------------
    # NEXASENSE ALERTS
    # ------------------------------------------

    if (
        "nexasense" in query_lower
        and (
            "alert" in query_lower
            or "notification" in query_lower
        )
    ):

        return (
            "If NexaSense is not sending alerts, verify that "
            "the sensor is connected and that notifications "
            "are enabled in the NexaHome application."
        )

    # ------------------------------------------
    # TECHNICAL ISSUES
    # ------------------------------------------

    if any(
        phrase in query_lower
        for phrase in [
            "cannot connect",
            "can't connect",
            "not connecting",
            "not working",
            "offline",
            "not responding",
            "error"
        ]
    ):

        return (
            "Please verify that the device is powered, check "
            "the network connection and supported connection "
            "range, then restart the device and try pairing again."
        )

    # ------------------------------------------
    # GENERIC FALLBACK
    # ------------------------------------------

    return (
        "I could not generate a precise answer at the moment. "
        "Please contact NexaHome Customer Support for further assistance."
    )


# ==========================================
# MAIN QUERY PROCESSING
# ==========================================

def process_query(
    query: str,
    agent: str,
    history: str = ""
):

    # ==========================================
    # 1. HUMAN SUPPORT REQUEST
    # ==========================================

    if is_human_support_request(query):

        final_response = (
            "I understand that you would like to speak with a "
            "human representative. Your request should be escalated "
            "to NexaHome Customer Support.\n\n"
            "Please provide the following details to help our "
            "support team assist you:\n\n"
            "• Product Name\n"
            "• Product ID, if available\n"
            "• Order ID, if applicable\n"
            "• Description of the issue\n"
            "• Relevant error message, if applicable"
        )

        return {
            "agent": agent,
            "response": final_response,
            "escalated": True,
            "sources": []
        }

    # ==========================================
    # 2. FAISS RETRIEVAL
    # ==========================================

    results = retriever.search(
        query,
        top_k=3
    )

    # ==========================================
    # 3. PREPARE KNOWLEDGE CONTEXT
    # ==========================================

    context_parts = []

    for result in results:

        context_parts.append(
            f"Source: {result['source']}\n"
            f"Content: {result['content']}"
        )

    context = "\n\n".join(context_parts)

    # ==========================================
    # 4. GROUNDED GEMINI PROMPT
    # ==========================================

    prompt = f"""
You are a customer support assistant for NexaHome.

The user's current query has already been classified by the
ML intent classifier and routed to the "{agent}" agent.

CURRENT USER QUERY:
{query}

PREVIOUS CONVERSATION:
{history if history else "No previous conversation."}

RELEVANT KNOWLEDGE BASE:
{context}

IMPORTANT INSTRUCTIONS:

1. Answer ONLY the current user's question.

2. Use previous conversation only when it provides useful
context for understanding the current question.

3. Never allow previous conversation to override the
meaning of the current user query.

4. Use the knowledge base as the factual source.

5. Do not invent product details, prices, warranty periods,
refund policies, delivery times, or troubleshooting steps.

6. If the knowledge base does not contain enough information,
clearly say that the available information is insufficient.

7. If the user asks about a specific product, use information
for that product only.

8. Ignore unrelated products and unrelated sections of the
knowledge base.

9. Do not reproduce the full knowledge-base content.

10. Extract only the facts required to answer the current question.

11. For simple factual questions, answer in 1–3 sentences.

12. For troubleshooting questions, provide only the relevant
troubleshooting steps.

13. If the issue cannot be resolved using the available
information, recommend contacting NexaHome Customer Support.

14. Do not claim that an action has been completed if the system
cannot actually perform that action.

15. Do not mention FAISS, embeddings, vector databases,
prompts, or internal implementation details.

16. Generate ONLY the final customer-facing response.

Keep the response concise, clear, and directly relevant.
"""

    # ==========================================
    # 5. GEMINI RESPONSE
    # ==========================================

    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if response.text:

            final_response = response.text.strip()

        else:

            final_response = generate_fallback_response(
                query,
                results
            )

    except Exception as e:

        print("Gemini unavailable:", e)

        # Gemini quota/network/API failure
        # Use local knowledge-based fallback.

        final_response = generate_fallback_response(
            query,
            results
        )

    # ==========================================
    # 6. ESCALATION DETECTION
    # ==========================================

    response_lower = final_response.lower()

    response_escalation = any(
        phrase in response_lower
        for phrase in [
            "should be escalated",
            "recommend escalating",
            "escalate your request",
            "escalate this issue",
            "escalating your request",
            "contact nexahome customer support"
        ]
    )

    should_escalate = response_escalation

    # ==========================================
    # 7. RETURN RESULT
    # ==========================================

    return {
        "agent": agent,
        "response": final_response,
        "escalated": should_escalate,
        "sources": [
            {
                "source": result["source"],
                "score": result["score"],
                "content": result["content"]
            }
            for result in results
        ]
    }