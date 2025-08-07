import datetime
import platform

from db.crud.crud_test_halper import CRUDTestHelper
from db.enums.status_enum import TestStatusEnum
from db.utils.name_formater import TestNameFormatter


class ResultRecorder:
    def __init__(self, db_helper):
        self.db_helper = db_helper
        self.test_crud = CRUDTestHelper(db_helper)

    def save(
            self,
            test_name: str,
            method_name: str,
            status_enum: TestStatusEnum,
            start: datetime.datetime,
            end: datetime.datetime,
            project_id: int,
            session_id: int,
            browser: str,
            author_id: int = None,
    ):
        with self.db_helper.session_scope() as session:
            self.test_crud.create_test(
                session=session,
                name=TestNameFormatter(test_name).get_method_name(),
                method_name=method_name,
                status_id=status_enum.value,
                start_time=start,
                end_time=end,
                project_id=project_id,
                session_id=session_id,
                env=platform.node() or platform.system(),
                browser=browser,
                author_id=author_id,
            )

    def update(
            self,
            test_id: int,
            status_enum: TestStatusEnum,
            project_id: int,
            author_id: int = None,
    ):
        with self.db_helper.session_scope() as session:
            self.test_crud.update_test_metadata_by_id(
                test_id=test_id,
                session=session,
                new_status_id=status_enum.value,
                new_project_id=project_id,
                new_author_id=author_id,
            )
