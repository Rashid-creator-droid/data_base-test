import pytest

from db.utils.executor_mock_utils import ExecutorMockUtils


class TestProcessingTestData:

    def test_mock_test_execution_and_update(self, test_id, db_helper, test_crud, delete_test):

        with db_helper.session_scope() as session:
            tests_to_update = test_crud.get_by_id(session, test_id)
            print(test_id)
            expected = ExecutorMockUtils.execute(tests_to_update)

            updated_tests = test_crud.get_by_id(session, test_id)


            assert expected is not None, f"Unexpected test ID: {test_id}"
            assert updated_tests.start_time == expected.start_time, f"Start time mismatch for test ID {test_id}"
            assert updated_tests.end_time == expected.end_time, f"End time mismatch for test ID {test_id}"
            assert updated_tests.status_id == expected.status_id, f"Status ID mismatch for test ID {test_id}"
