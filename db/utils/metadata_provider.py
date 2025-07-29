from db.crud.crud_author_halper import CRUDAuthorHelper
from db.crud.crud_project_halper import CRUDProjectHelper
from db.crud.crud_session_halper import CRUDSessionHelper


class MetadataProvider:
    def __init__(self, db_helper):
        self.db_helper = db_helper
        self.project_crud = CRUDProjectHelper(db_helper)
        self.session_crud = CRUDSessionHelper(db_helper)
        self.author_crud = CRUDAuthorHelper(db_helper)

    def get_or_create_project(self, project_name: str):
        with self.db_helper.session_scope() as session:
            project_id = self.project_crud.get_or_create_project(session, name=project_name)
            return project_id

    def create_session(self, build_number: int):
        with self.db_helper.session_scope() as session:
            session_id = self.session_crud.create_session(session, build_number=build_number)
            return session_id

    def get_or_create_author(self, author_name: str, email, login):
        with self.db_helper.session_scope() as session:
            author_id = self.author_crud.get_or_create_author(session, name=author_name, email=email, login=login)
            return author_id
