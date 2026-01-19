# Summary: Moved to app subdir for standard FastAPI structure (e.g., uvicorn app.main:app). Adjusted import for init_db.py (now relative). Added basic logging for startup/errors. Why: Enhances organization, follows conventions for scalability (e.g., easier testing/middleware addition). Impact: Backend now follows blueprint pattern; no breaking changes.

from fastapi import FastAPI, Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
import os
import logging

from dotenv import load_dotenv
load_dotenv()

from .init_db import init_db  # Relative import for same dir

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

app = FastAPI()

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Dependency for DB sessions
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
async def startup_event():
    try:
        init_db()  # Initialize schemas on startup
        logger.info("Database initialized on startup.")
    except Exception as e:
        logger.error(f"Startup error: {e}")

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/orchestrate/{task}")
def orchestrate(task: str, db: Session = Depends(get_db)):
    # Placeholder for LangGraph orchestrator call
    return {"task": task, "status": "processed"}  # Extend with actual logic