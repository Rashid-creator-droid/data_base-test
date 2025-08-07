from db.utils.run_test_utils import RunTestUtils


class TestProcessingTestData:
    def test_mock_test_execution_and_update(self, mock_test_path, test_id, db_helper, test_crud, delete_test, get_start_time, get_end_time):
        with db_helper.session_scope() as session:
            result = RunTestUtils().run_mock_test(mock_test_path, test_id)
            assert result.returncode == 0, "Mock test execution failed"

            updated_tests = test_crud.get_by_id(session, test_id)
            assert updated_tests.start_time != get_start_time, f"Start time mismatch for test ID {test_id}"
            assert updated_tests.end_time != get_end_time, f"End time mismatch for test ID {test_id}"
