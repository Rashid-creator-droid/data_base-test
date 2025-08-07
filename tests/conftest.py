import os

import pytest

from db.config.env_loader import EnvLoader
from db.config.json_loader import DataLoader
from db.crud.crud_test_halper import CRUDTestHelper
from db.db_halper.db_halper import DatabaseHelper
from db.utils.build_counter_util import BuildCounter
from db.utils.metadata_provider import MetadataProvider

_test_start_times = {}


@pytest.fixture(scope="session")
def data_loader():
    return DataLoader()


@pytest.fixture(scope="session")
def db_config():
    return DataLoader().get_test_data()


@pytest.fixture
def test_crud(db_helper):
    return CRUDTestHelper(db_helper)


@pytest.fixture(scope="session")
def db_helper():
    db_config = EnvLoader.get_db_config()
    helper = DatabaseHelper(
        user=db_config.user,
        password=db_config.password,
        host=db_config.host,
        port=db_config.port,
        db=db_config.db
    )
    return helper


@pytest.fixture(scope="session")
def build_counter():
    return BuildCounter()


@pytest.fixture(autouse=True)
def mock_test_path():
    return DataLoader().get_test_data().mock_test_folder


@pytest.fixture(scope="session")
def session_metadata(db_helper, build_counter, data_loader):
    build_num = data_loader.increment_build_number()
    provider = MetadataProvider()
    return provider.create_session(build_num)


@pytest.fixture(scope="session")
def author_metadata(db_helper, db_config):
    provider = MetadataProvider()
    return provider.get_or_create_author()


@pytest.fixture(scope="session")
def project_metadata(db_helper):
    provider = MetadataProvider()
    conftest_path = os.path.abspath(__file__)
    project_folder = os.path.basename(os.path.dirname(conftest_path))
    return provider.get_or_create_project(project_folder)
