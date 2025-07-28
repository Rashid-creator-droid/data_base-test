from sqlalchemy import Column, BigInteger, String

from db.db_halper.db_halper import Base


class Author(Base):
    __tablename__ = "author"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(1000), nullable=False)
    login = Column(String(1000), nullable=False, unique=True)
    email = Column(String(1000), nullable=False)