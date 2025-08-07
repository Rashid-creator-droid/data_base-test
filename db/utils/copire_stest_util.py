from typing import List

from db.config.env_loader import EnvLoader
from db.config.json_loader import DataLoader
from db.crud.crud_test_halper import CRUDTestHelper
from db.db_halper.db_halper import DatabaseHelper


class TestCopier:
    def __init__(self):
        db_config = EnvLoader.get_db_config()
        helper = DatabaseHelper(
            user=db_config.user,
            password=db_config.password,
            host=db_config.host,
            port=db_config.port,
            db=db_config.db
        )
        self.db_helper = helper
        self.test_crud = CRUDTestHelper(helper)

    def copy_tests(self, project_id, author_id) -> List[int]:
        with self.db_helper.session_scope() as session:
            tests = self.test_crud.get_tests_with_repeated_digits(session)
            if not tests:
                return []
            copied = self.test_crud.copy_tests_with_new_metadata(session, tests, project_id, author_id)
            copied_ids = [test.id for test in copied]
            return copied_ids
