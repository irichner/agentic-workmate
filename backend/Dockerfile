# Summary: Dockerfile for FastAPI backend. Installs dependencies, sets up LangGraph/LangChain, and runs the app. This file is placed in the backend/ directory to resolve the build context error during docker-compose up.

FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]