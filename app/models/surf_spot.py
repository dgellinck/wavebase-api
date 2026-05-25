from pydantic import BaseModel, Field
from typing import List, Optional


class SurfSpotCreate(BaseModel):
    name: str
    bullets: List[str] = Field(default_factory=list)

    latitude: float
    longitude: float

    country_id: Optional[str] = None
    description: str
