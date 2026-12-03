FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src

WORKDIR /app

# Install dependencies first (cached layer, changes rarely)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Project config (pytest path config lives here)
COPY pyproject.toml .

# Source and tests (change most often)
COPY src/ src/
COPY tests/ tests/

# Run tests by default; the container exit code is the test result
CMD ["pytest", "tests/", "-v", "--tb=short"]
