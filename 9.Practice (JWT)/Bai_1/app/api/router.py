from fastapi import APIRouter
from app.api.v1 import auth, admin

api_route = APIRouter()
api_route.include_router(auth.router)
api_route.include_router(admin.router)