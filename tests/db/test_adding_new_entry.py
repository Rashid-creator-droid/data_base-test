import os

import pytest

from db.config.json_loader import DataLoader
from db.crud.crud_test_halper import CRUDTestHelper
from db.utils.run_test_utils import RunTestUtils


class TestIntegrationSiteAndDB:
    def test_run_site_tests_and_check_db(self, db_helper):
        db_config = DataLoader().get_db_config()
        result = RunTestUtils().run_tests_from_list(db_config.tests_folder)
        assert result == 0, "UI tests failed, aborting DB checks"


        # crud = CRUDTestHelper(db_helper)
        #
        # with db_helper.session_scope() as session:

        #     test_data = crud.get_test_by_some_unique_field(session, "expected_value")
        #     assert test_data is not None
