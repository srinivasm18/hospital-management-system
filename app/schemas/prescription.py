from datetime import datetime

from pydantic import BaseModel


class PrescriptionCreate(BaseModel):
    medical_record_id: int
    medicine_name: str
    dosage: str
    frequency: str
    duration: str
    instructions: str | None = None


class PrescriptionUpdate(BaseModel):
    medicine_name: str | None = None
    dosage: str | None = None
    frequency: str | None = None
    duration: str | None = None
    instructions: str | None = None


class PrescriptionResponse(BaseModel):
    id: int
    medical_record_id: int
    medicine_name: str
    dosage: str
    frequency: str
    duration: str
    instructions: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }