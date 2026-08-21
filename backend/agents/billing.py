def billing_agent(message: str, context=None) -> str:
    message_lower = message.lower()

    if context:
        return context[0]

    if "refund" in message_lower:
        return (
            "For a refund request, please provide your order details. "
            "Our support team can then review the request."
        )

    if "payment" in message_lower or "paid" in message_lower:
        return (
            "If you have a payment-related issue, please provide your "
            "order ID and payment details so the issue can be reviewed."
        )

    if "invoice" in message_lower or "bill" in message_lower:
        return (
            "For invoice or billing information, please provide your "
            "order ID."
        )

    return (
        "I can help with payment, invoice, billing, and refund-related "
        "queries."
    )