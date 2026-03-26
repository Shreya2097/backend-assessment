import os
import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models.customer import Base

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """Wait for Postgres to be ready"""
    max_retries = 10
    for i in range(max_retries):
        try:
            Base.metadata.create_all(bind=engine)
            print("✅ Database tables initialized successfully")
            return
        except Exception as e:
            print(f"⏳ Database not ready yet (attempt {i+1}/{max_retries}): {e}")
            time.sleep(3)
    raise Exception("Could not connect to PostgreSQL after multiple retries")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()