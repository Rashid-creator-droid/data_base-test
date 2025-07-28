import logging
import os
import datetime

import pytest
from _pytest.fixtures import FixtureRequest
from py_selenium_auto.browsers.browser_services import BrowserServices
from py_selenium_auto_core.logging.logger import Logger
from py_selenium_auto_core.utilities.root_path_helper import RootPathHelper

from db.crud.test_crud import TestCRUD
from db.db_halper.db_halper import DatabaseHelper
from userinyerface.browsers.custom_startup import CustomStartup


db_helper = DatabaseHelper(user="root", password="mypassword", host="localhost", port="3306", db="union_reporting")

test_crud = TestCRUD(db_helper)
_test_start_times = {}

@pytest.fixture(scope="session", autouse=True)
def setup_session(request):
    work_dir = RootPathHelper.current_root_path(__file__)
    os.chdir(work_dir)
    Logger.info(f'Setting work_dir: {work_dir}')

    for log_name in [
        "selenium.webdriver.remote.remote_connection",
        "selenium.webdriver.common.selenium_manager",
        "urllib3.connectionpool",
    ]:
        logger = logging.getLogger(log_name)
        logger.disabled = True

    Logger.info("Setup startup config")
    BrowserServices.Instance.set_startup(CustomStartup())
    yield


@pytest.fixture(scope="function", autouse=True)
def setup_function(request: FixtureRequest):
    BrowserServices.Instance.browser.maximize()
    yield
    if BrowserServices.Instance.is_browser_started:
        Logger.info("Closing browser")
        BrowserServices.Instance.browser.quit()

@pytest.fixture(scope="function")
def db_session():
    with db_helper.session_scope() as session:
        yield session


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call":
        test_name = item.name
        test_outcome = "passed" if rep.passed else "failed" if rep.failed else "skipped"
        start = datetime.datetime.now()
        end = datetime.datetime.now()

        with db_helper.session_scope() as session:
            local_test_crud = TestCRUD(db_helper)
            local_test_crud.create_test(
                session=session,
                name=test_name,
                method_name=test_name,
                status_id=1 if test_outcome == "passed" else 2,
                start_time=start,
                end_time=end,
                project_id=1,
                session_id=1,
                env="test",
                browser="chrome",
                author_id=None,
            )