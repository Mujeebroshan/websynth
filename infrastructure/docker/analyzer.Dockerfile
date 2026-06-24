FROM python:3.13-slim

WORKDIR /app/services/analyzer
RUN pip install uv

COPY services/analyzer/pyproject.toml .
RUN uv pip install --system .

COPY services/analyzer/ .

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8002", "--reload"]
