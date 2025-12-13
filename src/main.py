from fastapi import FastAPI

from src.health.router import router as health_router
from src.phone.router import router as phone_router

app = FastAPI(title="Phone Address Microservice")

app.include_router(health_router)
app.include_router(phone_router)

