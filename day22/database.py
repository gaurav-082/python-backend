from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

engine = create_engine("sqlite:///./day22/company.db",connect_args={"check_same_thread": False})

SessionLocal  = sessionmaker(autocommit = False, autoflush= False, bind= engine)

class Base(DeclarativeBase):
    pass

def get_db():

    try:
        session = SessionLocal()
        yield session
    finally:
        session.close()