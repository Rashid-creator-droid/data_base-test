from contextlib import contextmanager

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

class DatabaseHelper:
    def __init__(self, user: str, password: str, host: str, port: str, db: str, echo: bool = False):
        self.database_url = f"mysql+pymysql://{user}:{password}@{host}:{port}/{db}"
        self.engine = create_engine(self.database_url, echo=echo, future=True)
        self.SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self.engine,
            future=True
        )

    def _get_session(self) -> Session:
        return self.SessionLocal()

    @contextmanager
    def session_scope(self):
        session = self._get_session()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()
