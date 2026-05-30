from fastapi import APIRouter
from app.models.user import UserCreate, LoginRequest
from app.managers.user_manager import UserManager
from app.routes.decorators import avoid_duplicates

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/")
@avoid_duplicates
async def create_user(user: UserCreate):
    return await UserManager.create_user(user.model_dump())


@router.post("/login")
async def login(data: LoginRequest):
    return await UserManager.login(data.email, data.password)
