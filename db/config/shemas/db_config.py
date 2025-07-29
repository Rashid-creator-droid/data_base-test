from typing import List

from pydantic import BaseModel

from db.config.shemas.author import AuthorInfo


class DBConfig(BaseModel):
    user: str
    password: str
    host: str
    port: str
    db: str
    tests_folder: List[str]
    build_number: int
    author: AuthorInfo
