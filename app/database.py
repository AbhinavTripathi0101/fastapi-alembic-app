"""Database configuration and session management."""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Change this with your actual password
DATABASE_URL = "postgresql+psycopg2://postgres:abhinav2002@localhost:5432/fastapi_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    """Yield a new database session and close it after use."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
