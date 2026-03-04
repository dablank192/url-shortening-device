from sqlmodel import Session, SQLModel, create_engine
from fastapi import Depends
from typing import Annotated
from app.core.config import setting



DATABASE_NAME = setting.database_name
sqlite_url = f"sqlite:///{DATABASE_NAME}"

engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

def create_db_and_table():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]