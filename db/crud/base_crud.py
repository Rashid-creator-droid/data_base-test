from typing import TypeVar, Generic, Type

from sqlalchemy.orm import Session

from db.models.base_model import BaseModel

T = TypeVar("T", bound=BaseModel)


class BaseCRUD(Generic[T]):
    def __init__(self, db_helper, model: Type[T]):
        self.db_helper = db_helper
        self.model = model

    def _create(self, session: Session, **kwargs) -> T:
        obj = self.model(**kwargs)
        session.add(obj)
        session.flush()
        session.refresh(obj)
        return obj

    def count(self, session: Session) -> int:
        return session.query(self.model).count()

    def get_by_id(self, session: Session, obj_id: int) -> T | None:
        return session.query(self.model).filter(self.model.id == obj_id).one_or_none()

    def delete_by_id(self, session: Session, obj_id: int) -> None:
        session.query(self.model).filter(self.model.id == obj_id).delete(synchronize_session=False)
