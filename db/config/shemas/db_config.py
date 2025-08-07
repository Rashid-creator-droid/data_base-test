from pydantic import BaseModel


class DBConfig(BaseModel):
    user: str
    password: str
    host: str
    port: str
    db: str
