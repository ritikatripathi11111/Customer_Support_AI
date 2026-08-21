def technical_agent(message: str, context=None) -> str:
    message_lower = message.lower()

    if context:
        return context[0]

    if "error" in message_lower or "bug" in message_lower:
        return (
            "Please provide the error message or describe what went "
            "wrong so I can help troubleshoot the issue."
        )

    if "not working" in message_lower:
        return (
            "I'm sorry you are facing this issue. Please describe what "
            "you were trying to do and what happened."
        )

    if "technical" in message_lower:
        return (
            "I can help troubleshoot technical issues. Please provide "
            "the error message or describe the problem."
        )

    return (
        "Please provide more details about the technical issue so "
        "I can help troubleshoot it."
    )