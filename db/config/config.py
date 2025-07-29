import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DB_CONFIG_PATH = os.path.join(BASE_DIR, "db_config.json")
TESTS_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "tests"))
