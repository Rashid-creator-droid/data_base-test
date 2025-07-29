from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from db.models.base_model import BaseModel


class Status(BaseModel):
    name: Mapped[str] = mapped_column(String(255), nullable=False)
