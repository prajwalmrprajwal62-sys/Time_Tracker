from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./Time_Tracker.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)
# Session factory (use `SessionLocal()` to get a new session)
SessionLocal = sessionmaker(bind=engine, autoflush=False)
# Declarative base for models
Base = declarative_base()