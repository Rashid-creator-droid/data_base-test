from sqlalchemy import Column, BigInteger, String, TIMESTAMP

from db.db_halper.db_halper import Base


class Session(Base):
    __tablename__ = "session"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    session_key = Column(String(1000), nullable=False)
    created_time = Column(TIMESTAMP)
    build_number = Column(BigInteger, nullable=False)