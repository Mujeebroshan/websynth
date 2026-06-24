FROM python:3.13-slim as base
WORKDIR /app
RUN pip install "litellm[proxy]" langfuse
COPY services/llm-gateway/litellm_config.yaml .
# LiteLLM proxy gateway
CMD ["litellm", "--config", "litellm_config.yaml", "--port", "4000"]
