from typing import Annotated
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase, sessionmaker
from sqlalchemy import Text, Integer, Boolean, text, String, create_engine

from app.config import DB_URI

intpk = Annotated[int, mapped_column(primary_key = True)]
stx = Annotated[str, mapped_column(String(255))]

engine = create_engine(DB_URI)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)



class Base(DeclarativeBase):
    pass
