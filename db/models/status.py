from sqlalchemy import Column, Integer, String

from db.db_halper.db_halper import Base


class Status(Base):
    __tablename__ = "status"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)