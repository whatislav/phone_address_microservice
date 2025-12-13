from fastapi import Depends, HTTPException, status
from fastapi.security import APIKeyHeader

from src.auth.config import auth_config

api_key_header = APIKeyHeader(name=auth_config.header_name, auto_error=False)


async def require_api_key(provided_key: str | None = Depends(api_key_header)) -> None:
    # тк авторизация простейшая через апи кей, то отдельный Service не создаем
    # если добавляется другой способ (jwt, Bearer), то стоит создать доп слой Service
    """Simple API-key check using header X-API-Key (configurable)."""
    if provided_key is None or provided_key != auth_config.api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
        )

