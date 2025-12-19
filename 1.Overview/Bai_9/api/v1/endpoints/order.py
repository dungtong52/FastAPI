from fastapi import APIRouter, Depends, status
from schemas.order import *
from services import order_service

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)

@router.post("", response_model=OrderResponse, status_code=201)
def create_order(data: OrderCreate):
    return order_service.create_order(data)

@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: int):
    return order_service.get_order(order_id)

@router.put("/{order_id}", response_model=OrderResponse)
def update_order(order_id: int, data: OrderUpdate):
    return order_service.update_order(order_id, data)

@router.delete("/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order(order_id: int):
    order_service.delete_order(order_id)

@router.get("/search", response_model=OrderListResponse)
def search_orders(params: OrderSearch = Depends()):
    items = order_service.search_orders(params)
    return {
        "total": len(items),
        "items": items
    }
