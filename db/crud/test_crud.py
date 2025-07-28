from datetime import datetime
from typing import Optional
from db.models.test import Test
from db.crud.base_crud import BaseCRUD

class TestCRUD(BaseCRUD):
    def __init__(self, db_helper):
        super().__init__(db_helper, Test)

    def create_test(
        self,
        session,
        name: str,
        method_name: str,
        status_id: int,
        start_time: datetime,
        end_time: datetime,
        project_id: Optional[int] = None,
        session_id: Optional[int] = None,
        env: str = "test",
        browser: str = "",
        author_id: Optional[int] = None,
    ):
        return self.create(
            session=session,
            name=name,
            method_name=method_name,
            status_id=status_id,
            start_time=start_time,
            end_time=end_time,
            project_id=project_id,
            session_id=session_id,
            env=env,
            browser=browser,
            author_id=author_id,
        )