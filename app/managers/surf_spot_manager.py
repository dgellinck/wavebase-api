from app.db import db
import uuid


class SurfSpotManager:
    @staticmethod
    async def create_surf_spot(data: dict):
        spot = {
            "_id": str(uuid.uuid4()),
            "name": data["name"],
            "bullets": data["bullets"],
            "latitude": data["latitude"],
            "longitude": data["longitude"],
            "country_id": data["country_id"],
            "description": data["description"],
        }
        await db.surf_spots.insert_one(spot)

        spot["id"] = spot.pop('_id')
        return spot

    @staticmethod
    async def get_surf_spots():
        pipeline = SurfSpotManager.__map_surf_spot_pipeline()

        return await db.surf_spots.aggregate(pipeline).to_list(length=None)

    @staticmethod
    async def get_surf_spot_by_id(spot_id: str):
        pipeline = [{"$match": {"_id": spot_id}}]
        pipeline += SurfSpotManager.__map_surf_spot_pipeline()

        return await db.surf_spots.aggregate(pipeline).to_list(length=None)

    @staticmethod
    def __map_surf_spot_pipeline():
        return [
            {
                "$lookup": {
                    "from": "countries",
                    "localField": "country_id",
                    "foreignField": "_id",
                    "as": "country"
                }
            },
            {"$unwind": {"path": "$country", "preserveNullAndEmptyArrays": True}},
            {
                "$project": {
                    "id": "$_id",
                    "_id": 0,
                    "name": 1,
                    "bullets": 1,
                    "latitude": 1,
                    "longitude": 1,
                    "description": 1,
                    "country": {
                        "id": "$country._id",
                        "name": "$country.name"
                    }
                }
            }
        ]
