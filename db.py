from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# SQLALCHEMY_DB_URL = 'postgresql+psycopg2://postgres:password@localhost/ToDoApplicationDB'
# SQLALCHEMY_DB_URL = 'sqlite:///./todosapp.db'
SQLALCHEMY_DB_URL = 'postgresql+psycopg2://postgres.ixdgauwogjeyjchapxyh:alif2543zawed@aws-1-ap-southeast-1.pooler.supabase.com:5432/postgres'
# SQLALCHEMY_DB_URL = 'postgresql+psycopg2://postgres.ixdgauwogjeyjchapxyh:alif2543zawed@aws-1-ap-southeast-1.pooler.supabase.com:5432/postgres'

engine = create_engine(SQLALCHEMY_DB_URL)
# engine = create_engine(SQLALCHEMY_DB_URL, connect_args={'check_same_thread': False})

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()