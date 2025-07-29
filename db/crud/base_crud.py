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

    def get_by_ids(self, session, ids: List[int]) -> List[Any]:
        return session.query(self.model).filter(self.model.id.in_(ids)).all()
