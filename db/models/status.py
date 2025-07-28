from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from db.models.base import Base


class Status(Base):
    name: Mapped[str] = mapped_column(String(255), nullable=False)