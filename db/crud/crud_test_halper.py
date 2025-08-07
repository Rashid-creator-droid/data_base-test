from datetime import datetime
from typing import Optional, List

from sqlalchemy import or_
from sqlalchemy.orm import Session

from db.crud.base_crud import BaseCRUD
from db.models.test import Test


class CRUDTestHelper(BaseCRUD[Test]):
    def __init__(self, db_helper):
        super().__init__(db_helper, Test)

    def create_test(
            self,
            session: Session,
            name: str,
            method_name: str,
            status_id: int,
            start_time: datetime,
            end_time: datetime,
            project_id: int,
            session_id: int,
            env: str,
            browser: str,
            author_id: Optional[int] = None,
    ) -> Test:
        return self._create(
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
            author_id=author_id
        )

    def get_tests_with_repeated_digits(self, session) -> List[Test]:
        repeated_patterns = [f"%{d}{d}%" for d in range(10)]
        like_filters = [self.model.id.like(pattern) for pattern in repeated_patterns]
        return session.query(self.model).filter(or_(*like_filters)).limit(10).all()

    @staticmethod
    def copy_tests_with_new_metadata(
            session: Session,
            tests: List[Test],
            new_project_id: int,
            new_author_id: Optional[int]
    ) -> List[Test]:
        copied_tests = []
        for test in tests:
            copied = Test(
                name=test.name,
                method_name=test.method_name,
                status_id=test.status_id,
                start_time=test.start_time,
                end_time=test.end_time,
                project_id=new_project_id,
                session_id=test.session_id,
                env=test.env,
                browser=test.browser,
                author_id=new_author_id,
            )
            session.add(copied)
            copied_tests.append(copied)
        session.flush()
        return copied_tests

    def update_test_metadata_by_id(
            self,
            session: Session,
            test_id: int,
            new_status_id: Optional[int] = None,
            new_project_id: Optional[int] = None,
            new_author_id: Optional[int] = None
    ) -> Optional[Test]:
        test = self.get_by_id(session, test_id)
        if not test:
            return None

        if new_status_id is not None:
            test.status_id = new_status_id
        if new_project_id is not None:
            test.project_id = new_project_id
        if new_author_id is not None:
            test.author_id = new_author_id

        session.add(test)
        return test
