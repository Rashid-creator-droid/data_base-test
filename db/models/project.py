from sqlalchemy import Column, BigInteger, String

from db.db_halper.db_halper import Base


class Project(Base):
    __tablename__ = "project"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(1000), nullable=False, unique=True)