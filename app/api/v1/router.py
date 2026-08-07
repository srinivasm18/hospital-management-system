from fastapi import APIRouter

from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.patient import router as patient_router
from app.api.v1.endpoints.doctor import router as doctor_router
from app.api.v1.endpoints.appointment import router as appointment_router
from app.api.v1.endpoints.dashboard import router as dashboard_router
from app.api.v1.endpoints.medical_record import (router as medical_record_router,)
from app.api.v1.endpoints.prescription import (router as prescription_router,)

api_router = APIRouter()

api_router.include_router(
    auth_router,
    prefix="/auth",
    tags=["Authentication"],
)

router = APIRouter()

api_router.include_router(
    doctor_router,
    prefix="/doctors",
    tags=["Doctors"],
)

api_router.include_router(
    appointment_router,
    prefix="/appointments",
    tags=["Appointments"],
)

api_router.include_router(
    dashboard_router,
    prefix="/dashboard",
    tags=["Dashboard"],
)

api_router.include_router(
    medical_record_router,
    prefix="/medical-records",
    tags=["Medical Records"],
)

api_router.include_router(
    prescription_router,
    prefix="/prescriptions",
    tags=["Prescriptions"],
)

api_router.include_router(
    patient_router,
    prefix="/patients",
    tags=["Patients"],
)
