import json
from typing import Optional

from pydantic import TypeAdapter

from db.config.config import TEST_DATA_PATH
from db.config.shemas.test_data import TestData


class DataLoader:
    test_data_path: str = TEST_DATA_PATH

    def __init__(
            self,
            test_data_path: Optional[str] = None,
    ):
        self.config_path = test_data_path or self.test_data_path

    @staticmethod
    def _read_json(path):
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data

    def _write_json(self, data):
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def get_test_data(self) -> TestData:
        data = self._read_json(self.config_path)
        return TypeAdapter(TestData).validate_python(data)

    def increment_build_number(self) -> int:
        data = self._read_json(self.config_path)
        config = TypeAdapter(TestData).validate_python(data)
        config.build_number += 1

        updated_data = config.model_dump()

        self._write_json(updated_data)
        return config.build_number
