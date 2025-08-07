import os

from dotenv import load_dotenv

from db.config.shemas.db_config import DBConfig


class EnvLoader:
    _user_data: DBConfig = None

    @classmethod
    def get_db_config(cls) -> DBConfig:
        if cls._user_data is None:
            load_dotenv()
            cls._user_data = DBConfig(
                user=os.environ.get("DB_USER", ""),
                password=os.environ.get("DB_PASSWORD", ""),
                host=os.environ.get("DB_HOST", ""),
                port=os.environ.get("DB_PORT", ""),
                db=os.environ.get("DB_NAME", ""),
            )
        return cls._user_data