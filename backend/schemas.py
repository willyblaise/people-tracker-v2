from pydantic import BaseModel, EmailStr
from typing import Optional

class PersonBase(BaseModel):
    first_name: str
    last_name: str

    email: Optional[EmailStr] = None
    phone_number: Optional[str] = None

    age: Optional[int] = None
    occupation: Optional[str] = None


class PersonCreate(PersonBase):
    pass


class PersonOut(PersonBase):
    id: int

    class Config:
        from_attributes = True
