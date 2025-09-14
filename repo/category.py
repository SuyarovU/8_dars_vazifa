from db.base import Session
from db.models import Category
from schemas.categories_schemas import CategoryCreate, CategoryUpdate

def create_category(category: CategoryCreate):
    with Session() as session:
        stmt = Category(**category.model_dump())
        session.add(stmt)
        session.commit()
        return "Kategoriya yaratildi"


def get_categories():
    with Session() as session:
        categories = session.query(Category).all()
        return categories
    
def get_category(category_id: int):
    with Session() as session:
        return session.query(Category).filter_by(id = category_id).first()
    

def update_category(category_id: int, category_data: CategoryUpdate):
    with Session() as session:
        category = session.query(Category).filter_by(id = category_id).first()
        if category:
            category.nomi = category_data.nomi
            session.commit()
    return "Kategoriya yangilandi!"
            
       
