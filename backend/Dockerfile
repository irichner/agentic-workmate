# Summary: Updated backend Dockerfile (this is the backend-specific one; do not update frontend/Dockerfile unless adding frontend services). Added COPY for app subdir, adjusted WORKDIR/CMD for structure. Why: Aligns with new backend/app layout; ensures correct code mounting in docker-compose. Impact: Builds backend container properly; no changes for frontend.

FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]