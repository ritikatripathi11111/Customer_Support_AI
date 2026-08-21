from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database.connection import client
from api.chat import router as chat_router
from api.auth import router as auth_router


app = FastAPI(
    title="Multi-Agent AI Customer Support"
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(
    auth_router,
    prefix="/auth",
    tags=["Authentication"]
)

app.include_router(
    chat_router,
    prefix="/chat",
    tags=["Chat"]
)


@app.get("/")
def home():
    try:
        client.admin.command("ping")

        return {
            "status": "success",
            "message": "MongoDB Connected Successfully"
        }

    except Exception as e:
        return {
            "status": "failed",
            "error": str(e)
        }