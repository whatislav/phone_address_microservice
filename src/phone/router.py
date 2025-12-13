from fastapi import APIRouter, Depends, HTTPException, status

from src.auth.dependencies import require_api_key
from src.phone.dependencies import PhoneServiceDep
from src.phone.exceptions import PhoneAlreadyExistsError, PhoneNotFoundError
from src.phone.schemas import PhoneAddress, PhoneAddressCreate, PhoneAddressUpdate

router = APIRouter(
    prefix="/phones",
    tags=["phones"],
    dependencies=[Depends(require_api_key)],
)


@router.get(
    "/{phone}",
    response_model=PhoneAddress,
    responses={404: {"description": "Phone not found"}},
)
async def get_address(phone: str, service: PhoneServiceDep) -> PhoneAddress:
    """Get phone-address pair by phone; 404 if not found."""
    try:
        return await service.get(phone)
    except PhoneNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=PhoneAddress,
    responses={409: {"description": "Phone already exists"}},
)
async def create_phone(data: PhoneAddressCreate, service: PhoneServiceDep) -> PhoneAddress:
    """Create a new phone-address pair; 409 if phone already exists."""
    try:
        return await service.create(data)
    except PhoneAlreadyExistsError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc


@router.put(
    "/{phone}",
    response_model=PhoneAddress,
    responses={404: {"description": "Phone not found"}},
)
async def update_address(phone: str, data: PhoneAddressUpdate, service: PhoneServiceDep) -> PhoneAddress:
    """Update address for a phone; return 200 with updated pair, 404 if missing."""
    # Возвращаем 200 с обновлённой парой, т.к. по ТЗ при обновлении ожидается 200,
    # и ТЗ не ограничивает ответ пустым телом.
    try:
        return await service.update(phone, data)
    except PhoneNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.delete(
    "/{phone}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={404: {"description": "Phone not found"}},
)
async def delete_phone(phone: str, service: PhoneServiceDep) -> None:
    """Delete phone-address pair; 204 on success, 404 if not found."""
    try:
        await service.delete(phone)
    except PhoneNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc

