from redis.asyncio import Redis

from src.phone.models import PhoneAddressModel
from src.phone.ports import PhoneRepositoryPort
from src.phone.utils import build_phone_key


class PhoneRepository(PhoneRepositoryPort):
    """Repository layer for phone-address storage."""

    def __init__(self, redis_client: Redis) -> None:
        self._redis = redis_client

    async def get(self, phone: str) -> PhoneAddressModel | None:
        """Fetch a phone-address pair; return None if not found."""
        address = await self._redis.get(build_phone_key(phone))
        if address is None:
            return None
        return PhoneAddressModel(phone=phone, address=address)

    async def create(self, model: PhoneAddressModel) -> None:
        """Create a new phone-address record."""
        await self._redis.set(build_phone_key(model.phone), model.address)

    async def update(self, model: PhoneAddressModel) -> None:
        """Update an existing phone-address record (upsert semantics in Redis)."""
        await self._redis.set(build_phone_key(model.phone), model.address)

    async def delete(self, phone: str) -> int:
        """Delete a phone-address record; returns number of deleted keys (0 or 1)."""
        return await self._redis.delete(build_phone_key(phone))

