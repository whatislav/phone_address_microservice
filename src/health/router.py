from fastapi import APIRouter, HTTPException, status
from redis.exceptions import RedisError

from src.dependencies import RedisDep
from src.health.schemas import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
async def health(redis_client: RedisDep) -> HealthResponse:
    # тк healthcheck простейший - не добавляем полноценную слоистую структуру
    # если будет разрастаться, то стоит добавить отдельный слой Serivce
    try:
        await redis_client.ping()
    except (RedisError, ConnectionError) as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Redis unavailable",
        ) from exc
    return HealthResponse(status="ok", redis="ok")

