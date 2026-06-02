# syntax=docker/dockerfile:1

# ---- Base ----
FROM python:3.11-slim AS base
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Install dependencies first for better layer caching.
COPY requirements.txt ./
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy source.
COPY . .

# ---- Security: run as a non-root user ----
RUN useradd --create-home --uid 10001 appuser \
    && chown -R appuser:appuser /app
USER appuser

# Healthcheck: verify the package imports cleanly.
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import src.config" || exit 1

# Default command runs the ingestion pipeline; override in compose as needed.
CMD ["python", "-m", "src.ingestion.pipeline"]
