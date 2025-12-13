from pydantic import BaseModel


class PhoneAddressModel(BaseModel):
    phone: str
    address: str

