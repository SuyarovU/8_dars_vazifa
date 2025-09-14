from fastapi import APIRouter
from repo.products import create_product, get_products, update_product, get_product
from schemas.products_schemas import ProductCreate


router = APIRouter(prefix="/product")


@router.post("/")
def add_product_api(data: ProductCreate):
    return create_product(data)


@router.get("/{product_id}")
def get_product_api(product_id: int):
    return get_product(product_id)

@router.get("/")
def get_products_api():
    return get_products()


@router.put("/{product_id}")
def update_category_api(product_id: int, product_data: dict):
    return update_product(product_id, product_data)


