FROM python:3.13-slim as base
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    UV_PROJECT_ENVIRONMENT="/app/.venv" \
    PATH="/app/.venv/bin:$PATH"

WORKDIR /app/apps/gateway
RUN pip install uv

FROM base as development
COPY apps/gateway/pyproject.toml .
# Install dependencies but don't install the project itself yet to cache layers
RUN uv sync --no-install-project

FROM base as production
COPY apps/gateway/pyproject.toml .
RUN uv sync --no-dev

COPY apps/gateway/ .
RUN uv pip install -e .

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
