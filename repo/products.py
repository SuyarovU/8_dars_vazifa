from db.base import Session
from db.models import Product, Category
from schemas.products_schemas import ProductCreate
from fastapi import HTTPException

def create_product(product: ProductCreate):
    with Session() as session:
        category = session.query(Category).filter_by(id = product.category_id).first()
        if not category:
            raise HTTPException(status_code=404, detail="Siz tanlagan kategoriya mavjud emas!")
        stmt = Product(**product.model_dump())
        session.add(stmt)
        session.commit()


def get_products():
    with Session() as session:
        products_list = []
        products = session.query(Product).all()
        for product in products:
            product_dict = {"nomi":product.nomi, 
                            "narxi":product.narxi, 
                            "kategoriyasi": product.category.nomi, 
                            "created_at": product.created_at,
                            "category_id": product.category_id
                            }
            products_list.append(product_dict)
        return products_list
    
def get_product(product_id):
    with Session() as session:
        product = session.query(Product).filter_by(id = product_id).first()
        product_dict = {"nomi":product.nomi, 
                            "narxi":product.narxi, 
                            "kategoriyasi": product.category.nomi, 
                            "created_at": product.created_at,
                            "category_id": product.category_id
                            }
        return product_dict
    

def update_product(product_id: int, product_data: dict):
    with Session() as session:
        filtered = {k:v for k, v in product_data.items() if v is not None}
        product = session.query(Product).filter_by(id = product_id).first()
        if product:
            for key, value in filtered.items():
                setattr(product, key, value) 
            session.commit()
            return "Product yangilandi!"

    