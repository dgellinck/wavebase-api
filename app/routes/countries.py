from fastapi import APIRouter
from app.models.country import CountryCreate
from app.managers.country_manager import CountryManager

router = APIRouter(
    prefix="/countries",
    tags=["countries"]
)


@router.post("/")
async def create_country(country: CountryCreate):
    created_country = await CountryManager.create_country(
        country
    )

    return created_country


@router.get("/")
async def get_countries():
    countries = await CountryManager.get_countries()

    return countries


@router.delete("/{country_id}")
async def delete_country(country_id: str):
    return await CountryManager.delete_country(country_id)
