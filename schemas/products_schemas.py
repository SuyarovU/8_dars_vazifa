from pydantic import BaseModel
from datetime import datetime


class ProductBase(BaseModel):
    nomi: str
    narxi: float
    image_url: str | None
    category_id: int


class ProductCreate(ProductBase):
    pass


class ProductResponse(ProductBase):
    id: int
    created_at: datetime