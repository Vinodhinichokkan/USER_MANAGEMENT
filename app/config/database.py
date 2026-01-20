from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv




load_dotenv()


DATABASE_URL = os.getenv("DATABASE_URL")

# if DATABASE_URL is None:
#     raise Exception("DATABASE_URL is not loaded from .env file")

engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False,bind=engine, autoflush=False)
Base = declarative_base()