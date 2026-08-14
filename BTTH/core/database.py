from sqlalchemy.orm import Session, sessionmaker, declarative_base
from sqlalchemy import create_engine
from fastapi import Depends
from typing import Annotated

URL_DATABASE = "mysql+pymysql://root:nam1238@127.0.0.1:3306/nghihelagi"

engine = create_engine(URL_DATABASE)

Base = declarative_base()

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

def create_all_models():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

database = Annotated[Session, Depends(get_db)]

