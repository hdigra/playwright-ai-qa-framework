# Owner: QA-007 — Lucas Silva (DevOps & CI/CD Engineer)
FROM mcr.microsoft.com/playwright/python:v1.49.1-noble

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    HEADLESS=true

COPY pyproject.toml README.md ./
COPY src/ ./src/
COPY agents/ ./agents/
COPY tests/ ./tests/

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -e ".[dev]"

CMD ["pytest", "-m", "smoke", "--browser", "chromium"]
