from fastapi import APIRouter, Depends
from app.auth import get_current_user
from app.managers.saved_spot_manager import SavedSpotManager

router = APIRouter(
    prefix="/users/me/saved-spots",
    tags=["saved-spots"]
)


@router.post("/{spot_id}")
async def save_spot(
        spot_id: str,
        user=Depends(get_current_user)
):
    return await SavedSpotManager.save_spot(user["user_id"], spot_id)


@router.delete("/{spot_id}")
async def remove_spot(
        spot_id: str,
        user=Depends(get_current_user)
):
    return await SavedSpotManager.remove_saved_spot(user["user_id"], spot_id)


@router.get("/")
async def get_saved_spots(user=Depends(get_current_user)):
    return await SavedSpotManager.get_saved_spots(user["user_id"])
