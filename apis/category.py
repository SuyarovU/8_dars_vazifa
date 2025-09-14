from fastapi import APIRouter
from repo.category import create_category, get_categories, update_category, get_category
from schemas.categories_schemas import CategoryCreate, CategoryUpdate


router = APIRouter(prefix="/category")


@router.post("/")
def add_category_api(data: CategoryCreate):
    return create_category(data)

@router.get("/{category_id}")
def get_category_api(category_id: int):
    return get_category(category_id)

@router.get("/")
def get_categories_api():
    return get_categories()

@router.put("/{category_id}")
def update_category_api(category_id: int, category_data: CategoryUpdate):
    return update_category(category_id, category_data)

