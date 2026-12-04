import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, orm, sessionmaker

load_dotenv()

db_url = os.getenv("DB_URL")

if not db_url:
    print("DB_URL not found in environment variables.")

engine = create_engine(db_url, echo=True, future=True)
session = sessionmaker(bind=engine, autocommit=False, autoflush=False, future=True)