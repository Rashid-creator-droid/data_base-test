import os

from dotenv import load_dotenv


load_dotenv()

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TEST_DATA_PATH = os.path.join(BASE_DIR, "test_data.json")
TESTS_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "tests"))
