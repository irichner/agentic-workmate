# Summary: Basic FastAPI app for orchestrator MVP. Includes health check and stub endpoints for agents/tools. Aligns with SOLID principles, uses dependency injection for DB. This file is placed in backend/app/ to serve as the entry point for the backend service.

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# CORS
origins = os.getenv("ALLOWED_ORIGINS", "").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DB Dependency
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class Task(BaseModel):
    task: str

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/orchestrate")
def orchestrate(task: Task, db: Session = Depends(get_db)):
    # Stub: Use LangGraph for orchestration (implement in phases)
    return {"result": f"Orchestrated: {task.task}", "status": "success"}

# Additional stubs for agents (e.g., /agents/knowledge/query)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)