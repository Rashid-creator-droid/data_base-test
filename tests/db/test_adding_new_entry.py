import os

import pytest

from db.crud.crud_test_halper import CRUDTestHelper
from db.utils.run_test_utils import RunTestUtils


class TestIntegrationSiteAndDB:
    def test_run_site_tests_and_check_db(self, db_helper):
        result = RunTestUtils().run_tests_in_folder("userinyerface")
        assert result == 0, "UI tests failed, aborting DB checks"


        # crud = CRUDTestHelper(db_helper)
        #
        # with db_helper.session_scope() as session:

        #     test_data = crud.get_test_by_some_unique_field(session, "expected_value")
        #     assert test_data is not None
