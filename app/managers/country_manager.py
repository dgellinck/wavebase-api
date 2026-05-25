from app.db import db


class CountryManager:

    @staticmethod
    async def create_country(country_data: dict):

        country = {
            "name": country_data["name"],
            "flag": country_data["flag"],
            "status": country_data["status"],
            "continent": country_data["continent"]
        }

        result = await db.countries.insert_one(country)

        country["_id"] = str(result.inserted_id)

        return country

    @staticmethod
    async def get_countries():

        countries = []

        async for country in db.countries.find():
            country["_id"] = str(country["_id"])
            countries.append(country)

        return countries
