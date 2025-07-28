from sqlalchemy import Column, BigInteger, String, Integer, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship, Mapped, mapped_column

from db.models.author import Author
from db.models.base_model import BaseModel
from db.models.project import Project
from db.models.session import Session
from db.models.status import Status


class Test(BaseModel):
    name: Mapped[str] = mapped_column(String(1000), nullable=False)
    status_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("status.id"))
    method_name: Mapped[str] = mapped_column(String(1000), nullable=False)
    project_id: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("project.id"))
    session_id: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("session.id"))
    start_time: Mapped[str | None] = mapped_column(TIMESTAMP)
    end_time: Mapped[str | None] = mapped_column(TIMESTAMP)
    env: Mapped[str] = mapped_column(String(200), nullable=False)
    browser: Mapped[str] = mapped_column(String(200), default="")
    author_id: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("author.id"))

    status: Mapped["Status"] = relationship("Status")
    project: Mapped["Project"] = relationship("Project")
    session: Mapped["Session"] = relationship("Session")
    author: Mapped["Author"] = relationship("Author")
