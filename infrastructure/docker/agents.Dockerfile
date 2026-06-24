FROM python:3.13-slim as base
WORKDIR /app
RUN pip install uv
COPY agents/pyproject.toml .
RUN uv sync --no-dev
ENV PATH="/app/.venv/bin:$PATH"
COPY agents/ .
CMD ["python", "src/main.py"]
