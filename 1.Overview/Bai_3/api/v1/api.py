from api.v1.endpoints import product
from fastapi import APIRouter

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(product.router, tags=["Products"])