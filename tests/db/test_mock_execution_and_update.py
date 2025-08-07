from db.utils.run_test_utils import RunTestUtils


class TestProcessingTestData:
    def test_mock_test_execution_and_update(self, mock_test_path, test_id, db_helper, test_crud, delete_test):
        with db_helper.session_scope() as session:
            tests_before_update = test_crud.get_by_id(session, test_id)

            result = RunTestUtils().run_mock_test(mock_test_path, test_id)
            assert result.returncode in (0, 1), "Mock test execution failed"

            updated_tests = test_crud.get_by_id(session, test_id)
            assert updated_tests.start_time == tests_before_update.start_time, f"Start time mismatch for test ID {test_id}"
            assert updated_tests.end_time == tests_before_update.end_time, f"End time mismatch for test ID {test_id}"
            assert updated_tests.status_id == tests_before_update.status_id, f"Status ID mismatch for test ID {test_id}"
