from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, EmailStr


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class SurfLevel(str, Enum):
    beginner = "Beginner"
    intermediate = "Intermediate"
    advanced = "Advanced"


class Currency(str, Enum):
    usd = "USD"
    eur = "EUR"
    gbp = "GBP"


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    birth_year: int = Field(ge=1900, le=2100)
    home_country: Optional[str] = Field(default=None)
    surf_types: list[str] = Field(default_factory=list)
    surf_level: Optional[SurfLevel] = Field(default=None)
    years_surfing: Optional[int] = Field(default=None, gt=0)
    display_currency: Currency
    password: str