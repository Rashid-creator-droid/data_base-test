from typing import List, Any


class BaseCRUD:
    def __init__(self, db_helper, model):
        self.db_helper = db_helper
        self.model = model

    def _create(self, session, **kwargs):
        obj = self.model(**kwargs)
        session.add(obj)
        session.flush()
        session.refresh(obj)
        return obj

    def count(self, session):
        return session.query(self.model).count()

    def get_by_id(self, session, test_id: int) -> Any:
        return session.query(self.model).filter(self.model.id == test_id).one_or_none()

    def delete_by_id(self, session, test_id: int):
        session.query(self.model).filter(self.model.id == test_id).delete(synchronize_session=False)
