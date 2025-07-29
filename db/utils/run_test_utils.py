import os
import pytest

from db.config.config import TESTS_DIR


class RunTestUtils:

    def __init__(self):
        self.project_root = TESTS_DIR

    def run_tests_from_list(self, test_folders: list[str]):

        if not test_folders:
            raise ValueError("Folder list is empty")

        test_paths = [os.path.join(self.project_root, folder) for folder in test_folders]
        return pytest.main(test_paths)