from typing import List, Optional
from pydantic import BaseModel, Field
from enum import Enum

class OrderStatus(str, Enum):
    pending = "pending"
    paid = "paid"
    shipped = "shipped"
    cancelled = "cancelled"

class OrderBase(BaseModel):
    customer_name: str = Field(..., min_length=3)
    total_amount: float = Field(..., gt=0)

class OrderCreate(OrderBase):
    pass

class OrderUpdate(BaseModel):
    customer_name: Optional[str] = Field(None, min_length=3)
    total_amount: Optional[float] = Field(None, gt=0)
    status: Optional[OrderStatus] = None

class OrderSearch(BaseModel):
    customer_name: Optional[str] = None
    min_amount: Optional[float] = None
    max_amount: Optional[float] = None
    status: Optional[OrderStatus] = None

class OrderResponse(OrderBase):
    id: int
    status: OrderStatus

class OrderListResponse(BaseModel):
    total: int
    items: List[OrderResponse]

