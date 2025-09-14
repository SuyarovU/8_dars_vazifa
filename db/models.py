from db.base import Base, engine
from sqlalchemy.orm import Mapped, mapped_column, declarative_mixin, relationship
from sqlalchemy import Integer, String, DateTime, func, Float, CheckConstraint, ForeignKey
from datetime import datetime


@declarative_mixin
class PrimaryKeyMixin:
    id: Mapped[int] = mapped_column(Integer, primary_key= True, autoincrement= True)


@declarative_mixin
class CreatedAtMixin:
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default= func.now())




class Category(Base, PrimaryKeyMixin, CreatedAtMixin):
    __tablename__ = "categories"
    nomi: Mapped[str] = mapped_column(String)

    product = relationship("Product", back_populates= "category")

    # def __repr__(self):
    #     print("Repo nomli funksiya ishladi!")
    #     return f"Category({self.id}, {self.nomi}, {self.created_at})"


class Product(Base, PrimaryKeyMixin, CreatedAtMixin):
    __tablename__ = "products"
    nomi: Mapped[str] = mapped_column(String)
    narxi: Mapped[float] = mapped_column(Float, CheckConstraint("narxi >= 0"))
    image_url: Mapped[str] = mapped_column(String, nullable=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))

    category = relationship("Category", back_populates= "product")

    # def __repr__(self):
    #     return f"{self.id}, {self.nomi}, {self.narxi}, {self.category.nomi}, {self.created_at}"

Base.metadata.create_all(engine)


    