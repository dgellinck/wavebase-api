from fastapi import FastAPI
from app.routes.countries import router as countries_router
from app.routes.users import router as users_router
from app.routes.surf_spots import router as surf_spots_router
from app.routes.saved_spots import router as saved_spots_router


app = FastAPI()

app.include_router(users_router)
app.include_router(countries_router)
app.include_router(surf_spots_router)
app.include_router(saved_spots_router)
