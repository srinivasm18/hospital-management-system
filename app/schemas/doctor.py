from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


class DoctorCreate(BaseModel):
    first_name: str = Field(..., min_length=2, max_length=50)
    last_name: str = Field(..., min_length=2, max_length=50)
    email: EmailStr
    phone: str = Field(..., min_length=10, max_length=15)
    specialization: str
    department: str
    qualification: str
    experience: int = Field(..., ge=0)
    consultation_fee: float = Field(..., ge=0)
    availability: bool = True


class DoctorUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    specialization: str | None = None
    department: str | None = None
    qualification: str | None = None
    experience: int | None = None
    consultation_fee: float | None = None
    availability: bool | None = None


class DoctorResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    phone: str
    specialization: str
    department: str
    qualification: str
    experience: int
    consultation_fee: float
    availability: bool
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }