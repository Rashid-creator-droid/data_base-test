import os
import subprocess
from typing import List

from db.config.config import TESTS_DIR


class UITestCollector:
    def __init__(self, folders: List[str]):
        self.folders = folders
        self.base_path = TESTS_DIR

    def collect_tests(self) -> List[str]:
        collected_tests = []

        for folder in self.folders:
            full_path = os.path.join(self.base_path, folder)
            if not os.path.exists(full_path):
                raise FileNotFoundError(f"Test folder not found: {full_path}")

            result = subprocess.run(
                ["pytest", full_path, "--collect-only", "-q", "--disable-warnings"],
                capture_output=True,
                text=True
            )
            tests = [
                line.strip() for line in result.stdout.strip().split("\n")
                if "::" in line and "test_" in line
            ]
            collected_tests.extend(tests)
        return sorted(set(collected_tests))
