from pydantic import BaseModel, EmailStr, Field
from datetime import datetime


class PatientCreate(BaseModel):
    first_name: str = Field(..., min_length=2, max_length=50)
    last_name: str = Field(..., min_length=2, max_length=50)
    age: int = Field(..., ge=0, le=120)
    gender: str
    phone: str = Field(..., min_length=10, max_length=15)
    email: EmailStr
    address: str


class PatientUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    age: int | None = Field(None, ge=0, le=120)
    gender: str | None = None
    phone: str | None = None
    email: EmailStr | None = None
    address: str | None = None


class PatientResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    age: int
    gender: str
    phone: str
    email: EmailStr
    address: str
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }