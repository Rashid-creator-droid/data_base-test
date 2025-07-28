from sqlalchemy import Column, BigInteger, String, TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column

from db.models.base import Base


class Session(Base):
    session_key: Mapped[str] = mapped_column(String(1000), nullable=False)
    created_time: Mapped[str | None] = mapped_column(TIMESTAMP)
    build_number: Mapped[int] = mapped_column(BigInteger, nullable=False)