from contextlib import contextmanager

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy import text

class DatabaseHelper:
    def __init__(self, user: str, password: str, host: str, port: str, db: str, echo: bool = False):
        self.database_url = f"mysql+pymysql://{user}:{password}@{host}:{port}/{db}"
        self.engine = create_engine(self.database_url, echo=True, future=True)
        self.SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self.engine,
            future=True
        )

    def get_session(self) -> Session:
        return self.SessionLocal()

    def close_engine(self):
        self.engine.dispose()

    @contextmanager
    def session_scope(self):
        session = self.get_session()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()


    def check_connection(self):
        try:
            with self.engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            print("Подключение к базе данных успешно")
        except Exception as e:
            print("Ошибка подключения:", e)