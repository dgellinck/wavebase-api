from fastapi import FastAPI
from app.routes.countries import router as countries_router

app = FastAPI()

app.include_router(countries_router)
