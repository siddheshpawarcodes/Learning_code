# NOT built or tested while writing this course (Docker was not available). Treat it as a starting
# point and check it against your hosting platform's documentation.
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app

# Install dependencies first: Docker caches this layer until requirements.txt changes.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy ONLY the application code (not tests, not .env).
COPY main.py db.py schemas.py security.py ./

# Do not run as root inside the container.
RUN useradd --create-home app && chown -R app /app
USER app

EXPOSE 8000
# Set SECRET_KEY, APP_ENV=production and DATABASE_URL as environment variables on the platform.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
