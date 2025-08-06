import datetime
import logging
import os

import pytest
from _pytest.fixtures import FixtureRequest
from py_selenium_auto.browsers.browser_services import BrowserServices
from py_selenium_auto_core.logging.logger import Logger
from py_selenium_auto_core.utilities.root_path_helper import RootPathHelper

from db.enums.report_phase import ReportPhase
from db.enums.status_enum import TestStatusEnum
from db.utils.metadata_provider import MetadataProvider
from db.utils.result_recorder import ResultRecorder
from userinyerface.browsers.custom_startup import CustomStartup

_test_start_times = {}


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_setup(item):
    _test_start_times[item.nodeid] = datetime.datetime.now()
    yield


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


@pytest.fixture(scope="session")
def project_metadata(db_helper):
    provider = MetadataProvider(db_helper)
    conftest_path = os.path.abspath(__file__)
    project_folder = os.path.basename(os.path.dirname(conftest_path))
    return provider.get_or_create_project(project_folder)


@pytest.fixture(scope="function", autouse=True)
def setup_function(request: FixtureRequest):
    BrowserServices.Instance.browser.maximize()
    yield
    if BrowserServices.Instance.is_browser_started:
        Logger.info("Closing browser")
        BrowserServices.Instance.browser.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    yield
# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     outcome = yield
#     rep = outcome.get_result()
#
#     if rep.when == ReportPhase.CALL.value:
#         status_enum = TestStatusEnum.from_pytest_report(rep)
#         start = _test_start_times.get(item.nodeid, datetime.datetime.now())
#         end = datetime.datetime.now()
#         project_id = item._request.getfixturevalue("project_metadata")
#         db_helper = item._request.getfixturevalue("db_helper")
#         session_id = item._request.getfixturevalue("session_metadata")
#         author_id = item._request.getfixturevalue("author_metadata")
#
#         recorder = ResultRecorder(db_helper)
#         recorder.save(
#             test_name=item.name,
#             method_name=item.nodeid,
#             status_enum=status_enum,
#             start=start,
#             end=end,
#             project_id=project_id,
#             session_id=session_id,
#             browser=BrowserServices.Instance.service_provider.settings_file().get("browserName"),
#             author_id=author_id
#         )
