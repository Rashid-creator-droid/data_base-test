import json
from typing import Optional

from pydantic import TypeAdapter

from db.config.config import DB_CONFIG_PATH
from db.config.shemas.db_config import DBConfig


class DataLoader:
    db_config_path: str = DB_CONFIG_PATH

    def __init__(
            self,
            db_config_path: Optional[str] = None,
    ):
        self.config_path = db_config_path or self.db_config_path

    @staticmethod
    def _read_json(path):
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data

    def get_db_config(self) -> DBConfig:
        data = self._read_json(self.config_path)
        return TypeAdapter(DBConfig).validate_python(data)
