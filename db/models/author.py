from sqlalchemy import Column, BigInteger, String
from sqlalchemy.orm import Mapped, mapped_column

from db.models.base import Base


class Author(Base):
    name: Mapped[str] = mapped_column(String(1000), nullable=False)
    login: Mapped[str] = mapped_column(String(1000), nullable=False, unique=True)
    email: Mapped[str] = mapped_column(String(1000), nullable=False)