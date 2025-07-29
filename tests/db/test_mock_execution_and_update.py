from db.utils.executor_mock_utils import ExecutorMockUtils


class TestProcessingTestData:
    def test_mock_test_execution_and_update(self, db_helper, copied_tests, test_crud):
        expected_data = {}

        with db_helper.session_scope() as session:
            tests_to_update = test_crud.get_by_ids(session, copied_tests)
            expected_data = ExecutorMockUtils.execute(tests_to_update)

        with db_helper.session_scope() as session:
            updated_tests = test_crud.get_by_ids(session, copied_tests)

            for test in updated_tests:
                expected = expected_data.get(test.id)
                assert expected is not None, f"Unexpected test ID: {test.id}"
                assert test.start_time == expected["start_time"], f"Start time mismatch for test ID {test.id}"
                assert test.end_time == expected["end_time"], f"End time mismatch for test ID {test.id}"
                assert test.status_id == expected["status_id"], f"Status ID mismatch for test ID {test.id}"
