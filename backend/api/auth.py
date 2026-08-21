from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from models.user import UserRegister, UserLogin
from services.auth_service import create_user, login_user
from dependencies.auth import get_current_user

router = APIRouter()


@router.post("/register")
def register(user: UserRegister):

    user_data = user.model_dump()

    user_id = create_user(user_data)

    if user_id is None:
        return {
            "message": "Email already exists"
        }

    return {
        "message": "User Registered Successfully",
        "user_id": user_id
    }


@router.post("/login")
def login(user: UserLogin):

    result = login_user(
        user.email,
        user.password
    )

    if result["success"] == False:
        return {
            "message": result["message"]
        }

    return result


@router.post("/token")
def token(form_data: OAuth2PasswordRequestForm = Depends()):

    result = login_user(
        form_data.username,
        form_data.password
    )

    if result["success"] == False:
        return {
            "message": result["message"]
        }

    return {
        "access_token": result["access_token"],
        "token_type": "bearer"
    }


@router.get("/profile")
def profile(current_user=Depends(get_current_user)):

    return {
        "message": "Authorized User",
        "user": current_user
    }