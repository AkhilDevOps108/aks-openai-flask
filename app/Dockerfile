# app/Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PORT=3000
EXPOSE 3000

# Using gunicorn for production
CMD ["gunicorn", "--bind", "0.0.0.0:3000", "app:app", "--workers", "2"]
