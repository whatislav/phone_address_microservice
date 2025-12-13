import pytest
from fastapi.testclient import TestClient

from src.main import app
from src.phone.dependencies import get_phone_service
from src.phone.models import PhoneAddressModel
from src.phone.ports import PhoneRepositoryPort
from src.phone.schemas import PhoneAddressCreate, PhoneAddressUpdate
from src.phone.service import PhoneService

API_KEY = "dev-key"
AUTH_HEADERS = {"X-API-Key": API_KEY}


class InMemoryRepository(PhoneRepositoryPort):
    """In-memory repository for testing phone-address operations."""

    def __init__(self) -> None:
        self._store: dict[str, str] = {}

    async def get(self, phone: str) -> PhoneAddressModel | None:
        address = self._store.get(phone)
        if address is None:
            return None
        return PhoneAddressModel(phone=phone, address=address)

    async def create(self, model: PhoneAddressModel) -> None:
        self._store[model.phone] = model.address

    async def update(self, model: PhoneAddressModel) -> None:
        self._store[model.phone] = model.address

    async def delete(self, phone: str) -> int:
        return int(self._store.pop(phone, None) is not None)


repo = InMemoryRepository()
service = PhoneService(repo)


def override_phone_service() -> PhoneService:
    """Override dependency to use shared in-memory repository for tests."""
    return service


@pytest.fixture(autouse=True)
def reset_repo() -> None:
    """Clear in-memory repo state between tests to avoid cross-test leakage."""
    repo._store.clear()


app.dependency_overrides[get_phone_service] = override_phone_service
client = TestClient(app)


def test_auth_required() -> None:
    """Authentication is required for all endpoints."""

    response = client.get("/phones/123")
    assert response.status_code == 401


def test_create_and_get() -> None:
    """Create a new phone-address pair and verify it can be retrieved."""

    payload = PhoneAddressCreate(phone="123", address="Street 1").model_dump()
    create_resp = client.post("/phones", json=payload, headers=AUTH_HEADERS)
    assert create_resp.status_code == 201

    get_resp = client.get("/phones/123", headers=AUTH_HEADERS)
    assert get_resp.status_code == 200
    assert get_resp.json() == {"phone": "123", "address": "Street 1"}


def test_create_conflict() -> None:
    """Attempt to create a duplicate phone-address pair and verify conflict response."""

    payload = PhoneAddressCreate(phone="999", address="Addr").model_dump()
    first = client.post("/phones", json=payload, headers=AUTH_HEADERS)
    assert first.status_code == 201

    second = client.post("/phones", json=payload, headers=AUTH_HEADERS)
    assert second.status_code == 409


def test_update() -> None:
    """Update an existing phone-address pair and verify the change."""
    
    payload = PhoneAddressCreate(phone="321", address="Old").model_dump()
    client.post("/phones", json=payload, headers=AUTH_HEADERS)

    upd = PhoneAddressUpdate(address="New").model_dump()
    update_resp = client.put("/phones/321", json=upd, headers=AUTH_HEADERS)
    assert update_resp.status_code == 200
    assert update_resp.json()["address"] == "New"


def test_delete() -> None:
    """Delete a phone-address pair and verify it is no longer retrievable."""
    
    payload = PhoneAddressCreate(phone="555", address="ToDelete").model_dump()
    client.post("/phones", json=payload, headers=AUTH_HEADERS)

    delete_resp = client.delete("/phones/555", headers=AUTH_HEADERS)
    assert delete_resp.status_code == 204

    get_resp = client.get("/phones/555", headers=AUTH_HEADERS)
    assert get_resp.status_code == 404

