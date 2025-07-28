from sqlalchemy import Column, BigInteger, String, Integer, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship

from db.db_halper.db_halper import Base


class Test(Base):
    __tablename__ = "test"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(1000), nullable=False)
    status_id = Column(Integer, ForeignKey("status.id"))
    method_name = Column(String(1000), nullable=False)
    project_id = Column(BigInteger, ForeignKey("project.id"))
    session_id = Column(BigInteger, ForeignKey("session.id"))
    start_time = Column(TIMESTAMP)
    end_time = Column(TIMESTAMP)
    env = Column(String(200), nullable=False)
    browser = Column(String(200), default="")
    author_id = Column(BigInteger, ForeignKey("author.id"))

    status = relationship("Status")
    project = relationship("Project")
    session = relationship("Session")
    author = relationship("Author")
