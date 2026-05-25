from enum import Enum

from pydantic import BaseModel


class Continent(str, Enum):
    africa = "Africa"
    antarctica = "Antarctica"
    asia = "Asia"
    europe = "Europe"
    north_america = "North America"
    south_america = "South America"
    oceania = "Oceania"

class CountryStatus(Enum):
    soon = 'soon'
    live = 'live'


class CountryCreate(BaseModel):
    name: str
    flag: str
    status: CountryStatus
    continent: Continent
