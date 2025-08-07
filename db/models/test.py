from sqlalchemy import BigInteger, String, Integer, ForeignKey, TIMESTAMP, DateTime
from sqlalchemy.orm import relationship, Mapped, mapped_column

from db.models.author import Author
from db.models.base_model import BaseModel
from db.models.project import Project
from db.models.session import Session
from db.models.status import Status


class Test(BaseModel):
    name: Mapped[str] = mapped_column(String(10000), nullable=False)
    status_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("status.id"))
    method_name: Mapped[str] = mapped_column(String(10000), nullable=False)
    project_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("project.id"), nullable=False)
    session_id: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("session.id"), nullable=False)
    start_time: Mapped[str | None] = mapped_column(TIMESTAMP)
    end_time: Mapped[str | None] = mapped_column(TIMESTAMP)
    env: Mapped[str] = mapped_column(String(255), nullable=False)
    browser: Mapped[str | None] = mapped_column(String(255))
    author_id: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("author.id"))

    status: Mapped["Status"] = relationship("Status")
    project: Mapped["Project"] = relationship("Project")
    session: Mapped["Session"] = relationship("Session")
    author: Mapped["Author"] = relationship("Author")
