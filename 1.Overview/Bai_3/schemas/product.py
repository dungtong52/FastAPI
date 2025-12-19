from typing import Optional
from pydantic import BaseModel

class ProductBase(BaseModel):
    name: str
    price: float

class ProductSearch(BaseModel):
    keyword: Optional[str] = None
    min_price: Optional[float] = None
    max_price: Optional[float] = None

class ProductResponse(ProductBase):
    id: int

class ProductListResponse(BaseModel):
    total: int
    items: list[ProductResponse]