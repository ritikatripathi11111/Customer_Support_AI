def product_agent(message: str, context=None) -> str:
    message_lower = message.lower()

    if context:
        return context[0]

    if "available" in message_lower or "availability" in message_lower:
        return (
            "Please provide the product name or product ID so I can "
            "help you with availability."
        )

    if "price" in message_lower or "cost" in message_lower:
        return (
            "Please provide the product name or product ID to check "
            "the product pricing."
        )

    if "product" in message_lower:
        return (
            "Please provide the product name or product ID and I can "
            "help with product-related information."
        )

    return (
        "I can help with product information, availability, and pricing."
    )