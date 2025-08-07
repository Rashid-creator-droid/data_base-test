from typing import Optional

from sqlalchemy.orm import Session

from db.crud.base_crud import BaseCRUD
from db.models.project import Project


class CRUDProjectHelper(BaseCRUD[Project]):
    def __init__(self, db_helper):
        super().__init__(db_helper, Project)

    def get_or_create_project(self, db_session: Session, name: str) -> int:
        existing: Optional[Project] = db_session.query(self.model).filter_by(name=name).first()
        if existing:
            return existing.id

        new_project = self._create(db_session, name=name)
        return new_project.id
