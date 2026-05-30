from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

load_dotenv('.env.shared')
load_dotenv('.env.secret')

MONGO_URL = os.getenv("MONGO_URL")
DB_NAME = os.getenv("DB_NAME")

client = AsyncIOMotorClient(MONGO_URL)

db = client[DB_NAME]


async def create_indexes():
    await db.users.create_index(
        "email",
        unique=True
    )
    await db.user_saved_spots.create_index(
        [("user_id", 1), ("spot_id", 1)],
        unique=True
    )

    await db.user_saved_spots.create_index("user_id")
