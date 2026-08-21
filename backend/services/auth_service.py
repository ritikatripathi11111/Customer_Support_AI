import bcrypt
from database.connection import users_collection
from utils.jwt_handler import create_access_token


def create_user(user_data):

    # Check if email already exists
    existing_user = users_collection.find_one(
        {"email": user_data["email"]}
    )

    if existing_user:
        return None

    # Hash password
    hashed_password = bcrypt.hashpw(
        user_data["password"].encode(),
        bcrypt.gensalt()
    )

    user_data["password"] = hashed_password.decode()

    result = users_collection.insert_one(user_data)

    return str(result.inserted_id)


def login_user(email, password):

    user = users_collection.find_one({"email": email})

    if not user:
        return {"success": False, "message": "User not found"}

    if not bcrypt.checkpw(
        password.encode(),
        user["password"].encode()
    ):
        return {"success": False, "message": "Invalid Password"}

    token = create_access_token(
        {
            "email": user["email"]
        }
    )

    return {
    "success": True,
    "message": "Login Successful",
    "user_id": str(user["_id"]),
    "access_token": token,
    "token_type": "bearer"
    }