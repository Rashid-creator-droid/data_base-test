import datetime

import pytest

from db.enums.report_phase import ReportPhase
from db.enums.status_enum import TestStatusEnum
from db.utils.result_recorder import ResultRecorder


_test_start_times = {}


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_setup(item):
    _test_start_times[item.nodeid] = datetime.datetime.now()
    yield


def pytest_addoption(parser):
    parser.addoption("--test-id", action="store", default=None, help="Test ID for simulated test")


@pytest.fixture
def test_id(request):
    return int(request.config.getoption("--test-id"))


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == ReportPhase.CALL.value:
        status_enum = TestStatusEnum.from_pytest_report(rep)
        start = _test_start_times.get(item.nodeid, datetime.datetime.now())
        end = datetime.datetime.now()
        db_helper = item._request.getfixturevalue("db_helper")
        test_id = item._request.getfixturevalue("test_id")

        recorder = ResultRecorder(db_helper)
        recorder.update(
            test_id=test_id,
            status_enum=status_enum,
            start=start,
            end=end,
        )
