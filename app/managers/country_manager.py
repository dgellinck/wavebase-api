import uuid

from app.db import db
from app.models.country import CountryCreate


class CountryManager:
    @staticmethod
    async def create_country(country_create: CountryCreate) -> dict:
        country_data = country_create.model_dump()
        country = {
            "_id": str(uuid.uuid4()),
            "name": country_data["name"],
            "flag": country_data["flag"],
            "status": country_data["status"],
            "continent": country_data["continent"]
        }

        result = await db.countries.insert_one(country)

        country["id"] = str(result.inserted_id)

        return country

    @staticmethod
    async def get_countries() -> list[dict]:
        countries = []
        async for country in db.countries.find():
            country["id"] = str(country.pop('_id'))
            countries.append(country)

        return countries

    @staticmethod
    async def delete_country(country_id: str):
        result = await db.countries.delete_one({"_id": country_id})

        return {
            "deleted": result.deleted_count == 1
        }
