from fastapi import APIRouter, Depends

from schemas.product import ProductListResponse, ProductSearch


router = APIRouter(prefix="/products")

@router.get("/search", response_model=ProductListResponse)
def search_products(params: ProductSearch = Depends()):
    products = [
        {"id": 1, "name": "Laptop", "price": 1500},
        {"id": 2, "name": "Mouse", "price": 20}
    ]

    result = products
    
    if params.keyword:
        result = [
            p for p in result
            if params.keyword.lower() in p["name"].lower()
        ]

    if params.min_price is not None:
        result = [
            p for p in result
            if p["price"] >= params.min_price
        ]

    if params.max_price is not None:
        result = [
            p for p in result
            if p["price"] <= params.max_price
        ]
    
    return {
        "total": len(result),
        "items": result
    }