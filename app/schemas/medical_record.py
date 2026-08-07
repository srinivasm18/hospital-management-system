from datetime import datetime

from pydantic import BaseModel


class MedicalRecordCreate(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_id: int
    diagnosis: str
    symptoms: str
    treatment: str
    notes: str | None = None


class MedicalRecordUpdate(BaseModel):
    diagnosis: str | None = None
    symptoms: str | None = None
    treatment: str | None = None
    notes: str | None = None


class MedicalRecordResponse(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    appointment_id: int
    diagnosis: str
    symptoms: str
    treatment: str
    notes: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }