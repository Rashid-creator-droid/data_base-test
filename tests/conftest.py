import pytest

from db.config.json_loader import DataLoader
from db.db_halper.db_halper import DatabaseHelper


_test_start_times = {}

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
