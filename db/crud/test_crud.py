from db.crud.base_crud import BaseCRUD
from db.models.test import Test


class TestCRUD(BaseCRUD):
    def __init__(self, db_session):
        super().__init__(db_session, Test)