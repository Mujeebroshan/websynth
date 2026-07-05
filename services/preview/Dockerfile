FROM python:3.11-slim

# Install Node.js for Vite and Next.js (Turbopack)
RUN apt-get update && apt-get install -y curl \
    && curl -fsSL https://deb.nodesource.com/setup_20.x | bash - \
    && apt-get install -y nodejs \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

ENV PYTHONPATH=/app/src
ENV PORT=8004

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8004"]
