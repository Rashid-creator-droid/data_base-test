from db.crud.base_crud import BaseCRUD
from db.models.author import Author


class CRUDAuthorHelper(BaseCRUD):
    def __init__(self, db_helper):
        super().__init__(db_helper, Author)

    def get_or_create_author(self, session, name, email, login) -> int:
        existing = session.query(Author).filter_by(name=name).first()
        if existing:
            return existing.id

        new_author = self._create(session, name=name, email=email, login=login)
        return new_author.id
