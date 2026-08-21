def order_agent(message: str, context=None) -> str:
    message_lower = message.lower()

    if context:
        return context[0]

    if "track" in message_lower or "tracking" in message_lower:
        return (
            "You can check your order tracking information using your "
            "order ID. If you still cannot locate the shipment, please "
            "contact customer support with your order ID."
        )

    if "where" in message_lower or "status" in message_lower:
        return (
            "You can check your order status using your order ID. "
            "If you need further assistance, please provide your order ID."
        )

    if "delivery" in message_lower or "arrive" in message_lower:
        return (
            "If your order has not arrived, please check the tracking "
            "information first. If the issue continues, contact customer "
            "support with your order ID."
        )

    return (
        "I can help with order status, delivery, and tracking. "
        "Please provide your order ID."
    )