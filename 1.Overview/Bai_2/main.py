from fastapi import FastAPI
from api.endpoints import service

app = FastAPI(title="Web Services API")

app.include_router(service.router)