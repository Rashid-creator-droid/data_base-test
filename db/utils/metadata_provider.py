from db.config.env_loader import EnvLoader
from db.config.json_loader import DataLoader
from db.crud.crud_author_halper import CRUDAuthorHelper
from db.crud.crud_project_halper import CRUDProjectHelper
from db.crud.crud_session_halper import CRUDSessionHelper
from db.db_halper.db_halper import DatabaseHelper


class MetadataProvider:
    def __init__(self):
        db_config = EnvLoader.get_db_config()
        helper = DatabaseHelper(
            user=db_config.user,
            password=db_config.password,
            host=db_config.host,
            port=db_config.port,
            db=db_config.db
        )
        self.db_config = db_config
        self.test_data = DataLoader().get_test_data()
        self.db_helper = helper
        self.project_crud = CRUDProjectHelper(self.db_helper)
        self.session_crud = CRUDSessionHelper(self.db_helper)
        self.author_crud = CRUDAuthorHelper(self.db_helper)

    def get_or_create_project(self, project_name: str):
        with self.db_helper.session_scope() as session:
            project_id = self.project_crud.get_or_create_project(session, name=project_name)
            return project_id

    def create_session(self, build_number: int):
        with self.db_helper.session_scope() as session:
            session_id = self.session_crud.create_session(session, build_number=build_number)
            return session_id

    def get_or_create_author(self):
        with self.db_helper.session_scope() as session:
            author_id = self.author_crud.get_or_create_author(
                session,
                name=self.test_data.author.name,
                email=self.test_data.author.email,
                login=self.test_data.author.login,
            )
            return author_id
