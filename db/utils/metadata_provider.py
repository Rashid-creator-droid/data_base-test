from db.crud.project_crud import ProjectCRUD
from db.crud.session_crud import SessionCRUD
from db.shemas.metadata import Metadata


class MetadataProvider:
    def __init__(self, db_helper):
        self.db_helper = db_helper
        self.project_crud = ProjectCRUD(db_helper)
        self.session_crud = SessionCRUD(db_helper)

    def get_or_create_metadata(self, project_name: str, build_number: int = 1) -> Metadata:
        with self.db_helper.session_scope() as session:
            project_id = self.project_crud.get_or_create(session, name=project_name)
            session_id = self.session_crud.create_session(session, build_number=build_number)
            return Metadata(project_id=project_id, session_id=session_id)