from typing import List

from pydantic import BaseModel

from db.config.shemas.author import AuthorInfo


class TestData(BaseModel):
    tests_folder: List[str]
    build_number: int
    author: AuthorInfo
    mock_test_folder: str
