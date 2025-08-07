import os
import subprocess

from db.config.config import TESTS_DIR


class RunTestUtils:
    @staticmethod
    def run_test(test_path):
        if not test_path:
            raise ValueError("Folder list is empty")

        project_root = os.path.abspath(os.path.join(TESTS_DIR, ".."))
        result = subprocess.run(["pytest", test_path], cwd=project_root, capture_output=True)
        return result

    @staticmethod
    def run_mock_test(test_path, test_id: int):
        project_root = TESTS_DIR
        result = subprocess.run(
            ["pytest", test_path, f"--test-id={test_id}"],
            cwd=project_root,
            capture_output=True,
            text=True
        )
        print(result.stdout)
        return result
