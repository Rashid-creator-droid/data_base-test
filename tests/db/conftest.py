import os

import pytest

from db.crud.crud_test_halper import CRUDTestHelper
from db.utils.metadata_provider import MetadataProvider


@pytest.fixture(scope="session")
def project_metadata(db_helper):
    provider = MetadataProvider(db_helper)
    conftest_path = os.path.abspath(__file__)
    project_folder = os.path.basename(os.path.dirname(conftest_path))
    return provider.get_or_create_project(project_folder)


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
def copied_tests(db_helper, project_metadata, author_metadata, test_crud):
    project_id = project_metadata
    author_id = author_metadata

    with db_helper.session_scope() as session:
        tests = test_crud.get_tests_with_repeated_digits(session)
        copied = test_crud.copy_tests_with_new_metadata(session, tests, project_id, author_id)
        copied_ids = [test.id for test in copied]

    yield copied_ids

    with db_helper.session_scope() as session:
        test_crud.delete_by_ids(session, copied_ids)
