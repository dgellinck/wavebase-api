from fastapi import APIRouter, HTTPException
from app.models.surf_spot import SurfSpotCreate
from app.managers.surf_spot_manager import SurfSpotManager

router = APIRouter(
    prefix="/surf-spots",
    tags=["surf-spots"]
)


@router.post("/")
async def create_surf_spot(spot: SurfSpotCreate):
    return await SurfSpotManager.create_surf_spot(spot.model_dump())


@router.get("/")
async def get_surf_spots():
    return await SurfSpotManager.get_surf_spots()


@router.get("/{spot_id}")
async def get_surf_spot_by_id(spot_id: str):

    spot = await SurfSpotManager.get_surf_spot_by_id(spot_id)

    if not spot:
        raise HTTPException(status_code=404, detail="Surf spot not found")

    return spot
