def faq_agent(message: str, context=None) -> str:
    message_lower = message.lower()

    if context:
        return context[0]

    if "password" in message_lower or "reset" in message_lower:
        return (
            "To reset your password, go to the login page and select "
            "'Forgot Password'. Follow the instructions sent to your "
            "registered email address."
        )

    if "login" in message_lower or "log in" in message_lower:
        return (
            "If you are unable to log in, please verify your email and "
            "password. You can also use the 'Forgot Password' option "
            "to reset your password."
        )

    if "account" in message_lower:
        return (
            "You can manage your account details from your profile "
            "settings."
        )

    return (
        "I can help with common account and frequently asked questions. "
        "Please provide a little more detail about your issue."
    )