from app.db import db
import uuid
from datetime import datetime


class SavedSpotManager:

    @staticmethod
    async def save_spot(user_id: str, spot_id: str):
        # prevent duplicates
        existing = await db.user_saved_spots.find_one({
            "user_id": user_id,
            "spot_id": spot_id
        })

        if existing:
            return {"message": "Already saved"}

        doc = {
            "_id": str(uuid.uuid4()),
            "user_id": user_id,
            "spot_id": spot_id,
            "created_at": datetime.utcnow()
        }

        await db.user_saved_spots.insert_one(doc)

        return {"message": "Spot saved"}

    @staticmethod
    async def remove_saved_spot(user_id: str, spot_id: str):

        result = await db.user_saved_spots.delete_one({
            "user_id": user_id,
            "spot_id": spot_id
        })

        return {"deleted": result.deleted_count == 1}

    @staticmethod
    async def get_saved_spots(user_id: str):
        pipeline = [
            {"$match": {"user_id": user_id}},
            {
                "$lookup": {
                    "from": "surf_spots",
                    "localField": "spot_id",
                    "foreignField": "_id",
                    "as": "spot"
                }
            },
            {"$unwind": "$spot"},
            {
                "$lookup": {
                    "from": "countries",
                    "localField": "spot.country_id",
                    "foreignField": "_id",
                    "as": "country"
                }
            },
            {"$unwind": {"path": "$country", "preserveNullAndEmptyArrays": True}},
            {
                "$project": {
                    "id": "$spot._id",
                    "name": "$spot.name",
                    "bullets": "$spot.bullets",
                    "latitude": "$spot.latitude",
                    "longitude": "$spot.longitude",
                    "description": "$spot.description",

                    "country": {
                        "id": "$country._id",
                        "name": "$country.name"
                    }
                }
            }
        ]

        return await db.user_saved_spots.aggregate(pipeline).to_list(length=None)
