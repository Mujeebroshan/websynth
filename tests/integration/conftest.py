import pytest
from httpx import AsyncClient

@pytest.fixture
def anyio_backend():
    return 'asyncio'

@pytest.fixture
async def api_client():
    # In a real setup, we would import the FastAPI app here
    # from apps.gateway.src.main import app
    # async with AsyncClient(app=app, base_url="http://test") as client:
    #     yield client
    pass
