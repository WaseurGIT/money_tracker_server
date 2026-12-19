import os
from dotenv import load_dotenv

from sqlalchemy import create_engine
# from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

SQLALCHEMY_DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# engine	Creates and manages database connectivity
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# SessionLocal	Creates individual database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base	Provides the foundation for your ORM models
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db  #yield db provides a database session to API endpoint.
    finally:
        db.close()