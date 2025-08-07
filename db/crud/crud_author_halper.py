from typing import Optional

from sqlalchemy.orm import Session as SASession

from db.crud.base_crud import BaseCRUD
from db.models.author import Author


class CRUDAuthorHelper(BaseCRUD[Author]):
    def __init__(self, db_helper):
        super().__init__(db_helper, Author)

    def get_or_create_author(
            self,
            db_session: SASession,
            name: str,
            email: str,
            login: str
    ) -> int:
        existing: Optional[Author] = db_session.query(self.model).filter_by(name=name).first()
        if existing:
            return existing.id

        new_author = self._create(db_session, name=name, email=email, login=login)
        return new_author.id
