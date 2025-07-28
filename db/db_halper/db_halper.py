from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


user = "myuser"
password = "mypassword"
host = "localhost"
port = "3306"
db = "union_reporting"

SQLALCHEMY_DATABASE_URL = f"mysql+pymysql://{user}:{password}@{host}:{port}/{db}"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()