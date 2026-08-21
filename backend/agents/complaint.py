def complaint_agent(message: str, context=None) -> str:
    message_lower = message.lower()

    if context:
        return context[0]

    if "refund" in message_lower:
        return (
            "I'm sorry you are facing this issue. "
            "For a refund, please provide your order ID so the request "
            "can be reviewed."
        )

    if (
        "complaint" in message_lower
        or "problem" in message_lower
        or "issue" in message_lower
    ):
        return (
            "I'm sorry for the inconvenience. Please describe the issue "
            "and provide your order ID if applicable."
        )

    if "return" in message_lower:
        return (
            "You can request a return by providing your order ID and "
            "the reason for the return."
        )

    return (
        "I'm here to help resolve your issue. Please provide more "
        "details about the problem."
    )