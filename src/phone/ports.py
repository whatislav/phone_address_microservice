from typing import Protocol

from src.phone.models import PhoneAddressModel


class PhoneRepositoryPort(Protocol):
    """Port interface for phone-address persistence."""

    async def get(self, phone: str) -> PhoneAddressModel | None:
        ...

    async def create(self, model: PhoneAddressModel) -> None:
        ...

    async def update(self, model: PhoneAddressModel) -> None:
        ...

    async def delete(self, phone: str) -> int:
        ...

