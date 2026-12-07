import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker 

from app.core.config import settings

engine = create_engine(settings.DB_URL, echo=True, future=True)
sessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False, future=True)

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()