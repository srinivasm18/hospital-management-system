from datetime import datetime

from pydantic import BaseModel


class BillingCreate(BaseModel):
    patient_id: int
    appointment_id: int
    consultation_fee: float
    medicine_fee: float = 0
    lab_fee: float = 0
    discount: float = 0
    tax: float = 0
    payment_method: str | None = None


class BillingUpdate(BaseModel):
    consultation_fee: float | None = None
    medicine_fee: float | None = None
    lab_fee: float | None = None
    discount: float | None = None
    tax: float | None = None
    payment_status: str | None = None
    payment_method: str | None = None


class BillingResponse(BaseModel):
    id: int
    patient_id: int
    appointment_id: int
    consultation_fee: float
    medicine_fee: float
    lab_fee: float
    discount: float
    tax: float
    total_amount: float
    payment_status: str
    payment_method: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }