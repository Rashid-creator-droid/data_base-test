from db.utils.run_test_utils import RunTestUtils


class TestIntegrationSiteAndDB:
    def test_run_site_tests_and_check_db(self, ui_test_path, test_count_before_after, db_config):
        result = RunTestUtils().run_test(ui_test_path)
        assert result.returncode == 0, "UI test execution failed"
