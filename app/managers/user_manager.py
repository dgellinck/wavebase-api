import uuid

from app.db import db
from passlib.context import CryptContext
from fastapi import HTTPException
from app.auth import create_access_token

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class UserManager:
    @staticmethod
    def hash_password(password: str) -> str:
        return pwd_context.hash(password)

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)

    @staticmethod
    async def create_user(user_data: dict):
        hashed_password = UserManager.hash_password(user_data["password"])

        user = {
            "_id": str(uuid.uuid4()),
            "name": user_data["name"],
            "email": user_data["email"],
            "birth_year": user_data["birth_year"],
            "home_country": user_data["home_country"],
            "surf_types": user_data["surf_types"],
            "surf_level": user_data["surf_level"],
            "years_surfing": user_data["years_surfing"],
            "display_currency": user_data["display_currency"],
            "password": hashed_password,
        }

        await db.users.insert_one(user)

        user["id"] = user.pop('_id')
        # never return password
        user.pop("password", None)

        return user

    @staticmethod
    async def login(email: str, password: str):
        user = await db.users.find_one({"email": email})

        if not user:
            raise HTTPException(status_code=401, detail="Invalid credentials")

        if not UserManager.verify_password(password, user["password"]):
            raise HTTPException(status_code=401, detail="Invalid credentials")

        token = create_access_token({
            "user_id": str(user["_id"]),
            "email": user["email"]
        })

        return {
            "access_token": token,
            "token_type": "bearer"
        }