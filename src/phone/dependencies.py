from typing import Annotated

from fastapi import Depends

from src.dependencies import RedisDep
from src.phone.repository import PhoneRepository
from src.phone.service import PhoneService


def get_phone_service(redis_client: RedisDep) -> PhoneService:
    """Factory: build PhoneService wired to a Redis-backed repository."""
    repository = PhoneRepository(redis_client)
    return PhoneService(repository)


PhoneServiceDep = Annotated[PhoneService, Depends(get_phone_service)]

