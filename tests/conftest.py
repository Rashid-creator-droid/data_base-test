import pytest

from db.config.json_loader import DataLoader
from db.crud.crud_test_halper import CRUDTestHelper
from db.db_halper.db_halper import DatabaseHelper
from db.utils.metadata_provider import MetadataProvider


_test_start_times = {}

@pytest.fixture(scope="session")
def data_loader():
    return DataLoader()

@pytest.fixture(scope="session")
def db_config():
    return DataLoader().get_db_config()

@pytest.fixture
def test_crud(db_helper):
    return CRUDTestHelper(db_helper)

@pytest.fixture(scope="session")
def db_helper():
    db_config = DataLoader().get_db_config()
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
    class Counter:
        def __init__(self):
            self.current = 0
        def next(self):
            self.current += 1
            return self.current
    return Counter()


@pytest.fixture(scope="session")
def session_metadata(db_helper, build_counter, data_loader):
    build_num = data_loader.increment_build_number()
    provider = MetadataProvider(db_helper)
    return provider.create_session(build_num)

@pytest.fixture(scope="session")
def author_metadata(db_helper, db_config):
    author_name = db_config.author.name
    author_email = db_config.author.email
    author_login = db_config.author.login
    provider = MetadataProvider(db_helper)
    return provider.get_or_create_author(author_name, author_email, author_login)