FROM mcr.microsoft.com/playwright/python:v1.60.0-jammy as base
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    UV_PROJECT_ENVIRONMENT="/app/.venv" \
    PATH="/app/.venv/bin:$PATH"

WORKDIR /app/services/crawler
RUN apt-get update && apt-get install -y build-essential
RUN pip install uv

FROM base as development
COPY services/crawler/pyproject.toml .
RUN uv sync --no-install-project

FROM base as production
COPY services/crawler/pyproject.toml services/crawler/README.md ./
RUN uv sync --no-dev
COPY services/crawler/ .
RUN uv pip install -e .

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8001"]
