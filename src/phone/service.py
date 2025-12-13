from src.phone.exceptions import PhoneAlreadyExistsError, PhoneNotFoundError
from src.phone.ports import PhoneRepositoryPort
from src.phone.schemas import PhoneAddress, PhoneAddressCreate, PhoneAddressUpdate
from src.phone.models import PhoneAddressModel


class PhoneService:
    """Service layer encapsulating business logic for phone-address pairs."""

    def __init__(self, repository: PhoneRepositoryPort) -> None:
        self._repository = repository

    async def get(self, phone: str) -> PhoneAddress:
        """Return phone-address pair by phone or raise PhoneNotFoundError."""
        model = await self._repository.get(phone)
        if model is None:
            raise PhoneNotFoundError(f"Phone {phone} not found")
        return PhoneAddress(phone=model.phone, address=model.address)

    async def create(self, data: PhoneAddressCreate) -> PhoneAddress:
        """Create new phone-address; raise if phone already exists."""
        existing = await self._repository.get(data.phone)
        if existing is not None:
            raise PhoneAlreadyExistsError(f"Phone {data.phone} already exists")
        model = PhoneAddressModel(phone=data.phone, address=data.address)
        await self._repository.create(model)
        return PhoneAddress(phone=model.phone, address=model.address)

    async def update(self, phone: str, data: PhoneAddressUpdate) -> PhoneAddress:
        """Update address for existing phone; raise if phone missing."""
        existing = await self._repository.get(phone)

        # проверка на наличие номера на уровне Service, тк Repository делает upsert
        if existing is None:
            raise PhoneNotFoundError(f"Phone {phone} not found")

        updated = PhoneAddressModel(phone=phone, address=data.address)
        await self._repository.update(updated)
        return PhoneAddress(phone=updated.phone, address=updated.address)

    async def delete(self, phone: str) -> None:
        """Delete phone-address pair; raise if phone not found."""
        deleted = await self._repository.delete(phone)
        if deleted == 0:
            raise PhoneNotFoundError(f"Phone {phone} not found")

