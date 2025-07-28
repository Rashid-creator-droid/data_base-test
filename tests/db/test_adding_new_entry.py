import os

import pytest

from db.crud.crud_test_halper import CRUDTestHelper


class TestIntegrationSiteAndDB:
    def test_run_site_tests_and_check_db(self, db_helper):
        root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        site_tests_path = os.path.join(root_dir, "tests", "userinyerface")

        result = pytest.main([site_tests_path])


        assert result == 0, "UI tests failed, aborting DB checks"


        # crud = CRUDTestHelper(db_helper)
        #
        # with db_helper.session_scope() as session:

        #     test_data = crud.get_test_by_some_unique_field(session, "expected_value")
        #     assert test_data is not None
