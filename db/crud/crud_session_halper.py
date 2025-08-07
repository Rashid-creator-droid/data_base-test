import datetime
import uuid

from sqlalchemy.orm import Session as SASession

from db.crud.base_crud import BaseCRUD
from db.models.session import Session


class CRUDSessionHelper(BaseCRUD[Session]):
    def __init__(self, db_helper):
        super().__init__(db_helper, Session)

    def create_session(self, db_session: SASession, build_number: int) -> int:
        session_key = str(uuid.uuid4())
        created_time = datetime.datetime.now()

        new_session = self._create(
            db_session,
            session_key=session_key,
            build_number=build_number,
            created_time=created_time
        )
        return new_session.id
