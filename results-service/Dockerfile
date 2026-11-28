
# syntax=docker/dockerfile:1.7

# ==================================
# Stage 1: Python application image
# ==================================

FROM python:3.11-slim

# Python runtime configuration
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Copy dependency definitions first
COPY requirements.txt .

# Install dependencies using BuildKit cache
RUN --mount=type=cache,target=/root/.cache/pip \
    python -m pip install \
    --disable-pip-version-check \
    -r requirements.txt

# Create an unprivileged application user
RUN addgroup --system appgroup \
    && adduser --system --ingroup appgroup --home /home/appuser appuser

# Copy application source with correct ownership
COPY --chown=appuser:appgroup app/ ./app/

# Run as non-root
USER appuser

EXPOSE 8002

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8002/health')" || exit 1

# Start FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8002"]
