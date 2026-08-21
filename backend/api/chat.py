from fastapi import APIRouter, Depends
from pydantic import BaseModel
from datetime import datetime

from dependencies.auth import get_current_user
from agents.router import route_query
from services.agent_service import process_query
from database.connection import chat_collection


router = APIRouter()


class ChatRequest(BaseModel):
    message: str
    session_id: str


@router.post("/message")
def chat_message(
    request: ChatRequest,
    current_user=Depends(get_current_user)
):

    message = request.message
    user_id = current_user["email"]
    session_id = request.session_id

    # ==========================================
    # 1. Retrieve current session history
    # ==========================================

    previous_chats = list(
        chat_collection.find(
            {
                "user_id": user_id,
                "session_id": session_id
            }
        )
        .sort("timestamp", -1)
        .limit(5)
    )

    previous_chats.reverse()

    conversation_context = []

    for chat in previous_chats:
        conversation_context.append(
            f"User: {chat['message']}\n"
            f"Assistant: {chat['response']}"
        )

    history = "\n\n".join(conversation_context)

    # ==========================================
    # 2. Prepare contextual query
    # ==========================================

    if history:
        contextual_message = f"""
Previous conversation:

{history}

Current user message:
{message}
"""
    else:
        contextual_message = message

    # ==========================================
    # 3. Intent detection
    # ==========================================

    routing = route_query(message)

    # ==========================================
    # 4. Generate response
    # ==========================================

    result = process_query(
        message,
        routing["agent"],
        history
    )

    # ==========================================
    # 5. Save conversation with session ID
    # ==========================================

    chat_collection.insert_one({
        "user_id": user_id,
        "session_id": session_id,
        "message": message,
        "response": result["response"],
        "intent": routing["intent"],
        "agent": result["agent"],
        "timestamp": datetime.utcnow()
    })

    # ==========================================
    # 6. Return response
    # ==========================================

    return {
        "message": message,
        "intent": routing["intent"],
        "agent": result["agent"],
        "response": result["response"],
        "sources": result["sources"],
        "session_id": session_id,
        "escalated": result["escalated"],
        "user": current_user
    }