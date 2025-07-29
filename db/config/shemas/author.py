from pydantic import BaseModel


class AuthorInfo(BaseModel):
    name: str
    email: str
    login: str
