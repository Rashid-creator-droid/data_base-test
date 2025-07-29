import os
import pytest

from db.config.config import TEST_DIR_PATH


class RunTestUtils:
    _BASE_TESTS_FOLDER=

    def __init__(self):
        self.project_root = TEST_DIR_PATH

    def run_tests_in_folder(self, test_folder_name: str):
        test_path = os.path.join(self.project_root, "tests", test_folder_name)
        return pytest.main([test_path])