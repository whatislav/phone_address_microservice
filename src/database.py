from collections.abc import AsyncIterator

import redis.asyncio as redis

from src.config import settings


async def get_redis() -> AsyncIterator[redis.Redis]:
    """Create and yield Redis client"""
    client: redis.Redis = redis.Redis(
        host=settings.redis_host,
        port=settings.redis_port,
        db=settings.redis_db,
        decode_responses=True,
    )
    try:
        yield client
    finally:
        await client.aclose()

