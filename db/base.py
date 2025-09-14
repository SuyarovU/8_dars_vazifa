from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker
from sqlalchemy import create_engine


engine = create_engine('sqlite:///fn32.db')

Session = sessionmaker(bind = engine)



class Base(DeclarativeBase):
    pass


