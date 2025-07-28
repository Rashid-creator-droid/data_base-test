import datetime
import platform

from db.crud.crud_test_halper import CRUDTestHelper
from db.enums.status_enum import TestStatusEnum
from db.utils.name_formater import TestNameFormatter


class ResultRecorder:
    def __init__(self, db_helper, browser="chrome", author_id=None):
        self.db_helper = db_helper
        self.browser = browser
        self.author_id = author_id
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
                browser=self.browser,
                author_id=self.author_id,
            )