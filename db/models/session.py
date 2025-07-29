from sqlalchemy import BigInteger, String, TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column

from db.models.base_model import BaseModel


class Session(BaseModel):
    session_key: Mapped[str] = mapped_column(String(1000), nullable=False)
    created_time: Mapped[str] = mapped_column(TIMESTAMP, nullable=False)
    build_number: Mapped[int] = mapped_column(BigInteger, nullable=False)
