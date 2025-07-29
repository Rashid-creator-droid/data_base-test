from datetime import datetime
from typing import Optional, List
from db.models.test import Test
from db.crud.base_crud import BaseCRUD
from sqlalchemy import or_


class CRUDTestHelper(BaseCRUD):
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
        project_id: int,
        session_id: int,
        env: str,
        browser: str,
        author_id: Optional[int] = None,
    ):
        return self._create(session=session, name=name, method_name=method_name, status_id=status_id,
                            start_time=start_time, end_time=end_time, project_id=project_id, session_id=session_id,
                            env=env, browser=browser, author_id=author_id)


    def get_tests_with_repeated_digits(self, session):
        repeated_patterns = [f"%{d}{d}%" for d in range(10)]
        like_filters = [Test.id.like(pattern) for pattern in repeated_patterns]

        return session.query(self.model)\
            .filter(or_(*like_filters))\
            .limit(10)\
            .all()

    @staticmethod
    def copy_tests_with_new_metadata(
            session,
            tests: List[Test],
            new_project_id: int,
            new_author_id: int | None
    ):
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

    @staticmethod
    def delete_tests(tests: List[Test], session):
        for test in tests:
            session.delete(test)
