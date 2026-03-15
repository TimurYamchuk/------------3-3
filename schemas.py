from pydantic import BaseModel
from typing import List

class ProductBase(BaseModel):
    name: str
    price: float
    description: str | None = None

class ProductResponse(ProductBase):
    id: int

    class Config:
        from_attributes = True

class PaginatedProductsResponse(BaseModel):
    total: int
    page: int
    size: int
    items: List[ProductResponse]