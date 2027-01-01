from sqlalchemy import create_engine

from sqlalchemy.orm import sessionmaker, DeclarativeBase

engine = create_engine("sqlite:///day19/company.db")

class Base(DeclarativeBase):
    pass

SessionLocal = sessionmaker(bind= engine)