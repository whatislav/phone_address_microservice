from pydantic import BaseModel, Field


class PhoneAddressCreate(BaseModel):
    phone: str = Field(..., description="Phone number used as the key")
    address: str = Field(..., description="Address associated with the phone number")


class PhoneAddressUpdate(BaseModel):
    address: str = Field(..., description="New address value")


class PhoneAddress(BaseModel):
    phone: str
    address: str

