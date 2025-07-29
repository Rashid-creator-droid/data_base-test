from db.config.json_loader import DataLoader
from db.crud.crud_test_halper import CRUDTestHelper
from db.utils.run_test_utils import RunTestUtils


class TestIntegrationSiteAndDB:
    def test_run_site_tests_and_check_db(self, db_helper):
        test_crud = CRUDTestHelper(db_helper)

        with db_helper.session_scope() as session:
            count_before = session.query(test_crud.model).count()

        db_config = DataLoader().get_db_config()
        result = RunTestUtils().run_tests_from_list(db_config.tests_folder)

        with db_helper.session_scope() as session:
            count_after = session.query(test_crud.model).count()

        assert result, "No tests were run"
        assert count_after > count_before, "No new test records were added to the database"
