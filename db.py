from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

SQLALCHEMY_DB_URL = 'postgresql+psycopg2://postgres:password@localhost/ToDoApplicationDB'

engine = create_engine(SQLALCHEMY_DB_URL)

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()