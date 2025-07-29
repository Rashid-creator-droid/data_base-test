from typing import List

from pydantic import BaseModel

class DBConfig(BaseModel):
    user: str
    password: str
    host: str
    port: str
    db: str
    tests_folder: List[str]
    build_number: int