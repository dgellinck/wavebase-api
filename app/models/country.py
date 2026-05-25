from pydantic import BaseModel


class CountryCreate(BaseModel):
    name: str
    flag: str
    status: str
    continent: str
