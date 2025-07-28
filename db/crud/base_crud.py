class BaseCRUD:
    def __init__(self, db_helper, model):
        self.db_helper = db_helper
        self.model = model

    def create(self, session, **kwargs):
        obj = self.model(**kwargs)
        session.add(obj)
        session.flush()
        session.refresh(obj)
        return obj