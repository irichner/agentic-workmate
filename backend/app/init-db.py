# Summary: Adjusted import path for main.py integration (now in app subdir). No functional changes; ensures modular backend structure for better organization (e.g., separates core app from root). Why: Aligns with standard FastAPI project layout; improves scalability. Impact: None—code remains identical.

import os
from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.exc import SQLAlchemyError

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Database connection from .env
DATABASE_URL = os.getenv("DATABASE_URL")

Base = declarative_base()
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

# Define tables
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    role = Column(String(50), nullable=False)  # e.g., 'employee', 'manager'
    skills = Column(Text)  # JSON string for skills list
    goals = Column(Text)  # JSON string for personalized goals

class Audit(Base):
    __tablename__ = 'audits'
    id = Column(Integer, primary_key=True)
    action = Column(String(100), nullable=False)  # e.g., 'user_provisioned'
    user_id = Column(Integer, ForeignKey('users.id'))
    timestamp = Column(String(50), nullable=False)  # ISO format
    details = Column(Text)

class AgentConfig(Base):
    __tablename__ = 'agent_configs'
    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)  # e.g., 'knowledge_agent'
    description = Column(Text)
    active = Column(Boolean, default=True)

class Tool(Base):
    __tablename__ = 'tools'
    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)
    endpoint = Column(String(200), nullable=False)  # MCP endpoint URL
    description = Column(Text)

def init_db():
    try:
        Base.metadata.create_all(engine)
        print("Database schemas initialized successfully.")
    except SQLAlchemyError as e:
        print(f"Error initializing schemas: {e}")

if __name__ == "__main__":
    init_db()