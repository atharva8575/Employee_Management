from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from fastapi import FastAPI
import os
from dotenv import load_dotenv

app=FastAPI()

load_dotenv()

# DATABASE_URL="sqlite:///./emp1.db"
DATABASE_URL=os.getenv("DATABASE_URL")

engine=create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base=declarative_base()

def get_db():
    """
    here these provides sqlalchemy session

    these creates new session for each request
    and provide yeild for each api endpoint

    and ensure that session is closed after request is completeted


    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

