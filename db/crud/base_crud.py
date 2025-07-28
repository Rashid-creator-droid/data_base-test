class BaseCRUD:
    def __init__(self, db_session, model):
        self.db = db_session
        self.model = model

    def create(self, **kwargs):
        obj = self.model(**kwargs)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj