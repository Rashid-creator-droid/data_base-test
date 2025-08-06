import os

import pytest

from db.config.json_loader import DataLoader
from db.crud.crud_test_halper import CRUDTestHelper
from db.db_halper.db_halper import DatabaseHelper
from db.utils.copire_stest_util import TestCopier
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


@pytest.fixture()
def delete_test(db_helper, test_crud, test_id):
    yield
    with db_helper.session_scope() as session:
        test_crud.delete_by_id(session, test_id)

def pytest_generate_tests(metafunc):
    if 'test_id' in metafunc.fixturenames:
        provider = MetadataProvider()
        conftest_path = os.path.abspath(__file__)
        project_folder = os.path.basename(os.path.dirname(conftest_path))
        test_copied = TestCopier().copy_tests(
            author_id=provider.get_or_create_author(),
            project_id=provider.get_or_create_project(project_folder)
        )
        metafunc.parametrize("test_id", test_copied)
