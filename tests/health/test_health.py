from fastapi.testclient import TestClient

from src.database import get_redis
from src.main import app


class DummyRedis:
    """Minimal Redis stub for health-check tests."""

    async def ping(self) -> bool:
        return True

    async def aclose(self) -> None:
        return None


async def override_get_redis():
    """Dependency override yielding a dummy Redis client."""
    client = DummyRedis()
    try:
        yield client
    finally:
        await client.aclose()


app.dependency_overrides[get_redis] = override_get_redis
client = TestClient(app)


def test_health_ok() -> None:
    """Health endpoint should report ok when Redis ping succeeds."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "redis": "ok"}

