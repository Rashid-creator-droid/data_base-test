import os
import subprocess

from db.config.config import TESTS_DIR


class RunTestUtils:
    def __init__(self):
        self.project_root = TESTS_DIR

    def run_tests_from_list(self, test_folders: list[str]) -> bool:
        if not test_folders:
            raise ValueError("Folder list is empty")

        for folder in test_folders:
            test_path = os.path.join(self.project_root, folder)
            result = subprocess.run(["pytest", test_path], capture_output=True)

            if result.returncode not in (0, 1):
                return False
        return True
