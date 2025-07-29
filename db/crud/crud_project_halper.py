from db.crud.base_crud import BaseCRUD
from db.models.project import Project


class CRUDProjectHelper(BaseCRUD):
    def __init__(self, db_helper):
        super().__init__(db_helper, Project)

    def get_or_create_project(self, session, name: str) -> int:
        existing = session.query(Project).filter_by(name=name).first()
        if existing:
            return existing.id

        new_project = self._create(session, name=name)
        return new_project.id
