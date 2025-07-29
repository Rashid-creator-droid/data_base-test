import pytest

from db.config.json_loader import DataLoader
from db.crud.crud_test_halper import CRUDTestHelper



@pytest.fixture(scope="session")
def db_config():
    return DataLoader().get_db_config()

@pytest.fixture
def test_crud(db_helper):
    return CRUDTestHelper(db_helper)


@pytest.fixture
def test_count_before_after(db_helper):
    test_crud = CRUDTestHelper(db_helper)

    with db_helper.session_scope() as session:
        count_before = test_crud.count(session)

    yield count_before

    with db_helper.session_scope() as session:
        count_after = test_crud.count(session)
        assert count_after > count_before, "No new test records were added"


@pytest.fixture
def copied_tests(db_helper, session_metadata):
    test_crud = CRUDTestHelper(db_helper)
    project_id = session_metadata.project_id
    author_id = None

    with db_helper.session_scope() as session:
        tests = test_crud.get_tests_with_repeated_digits(session)
        copied = test_crud.copy_tests_with_new_metadata(session, tests, project_id, author_id)
        copied_ids = [test.id for test in copied]

    yield copied_ids

    with db_helper.session_scope() as session:
        to_delete = session.query(test_crud.model).filter(
            test_crud.model.id.in_(copied_ids)
        ).all()
        test_crud.delete_tests(to_delete, session)
