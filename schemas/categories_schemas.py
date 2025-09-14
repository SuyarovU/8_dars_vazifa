from pydantic import BaseModel
from datetime import datetime


class CategoryBase(BaseModel):
    nomi: str


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(CategoryBase):
    pass


class CategoryResponse(CategoryBase):
    id: int
    created_at: datetime