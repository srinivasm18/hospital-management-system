from fastapi import FastAPI

from app.api.v1.router import api_router
from app.db.database import Base, engine

# Import all models here
from app.models.user import User
from app.models.patient import Patient
from app.models.doctor import Doctor
from app.models.appointment import Appointment
from app.models.medical_record import MedicalRecord
from app.models.prescription import Prescription
from app.models.billing import Billing
from app.exceptions.custom_exceptions import (
    ResourceNotFoundException,
    BadRequestException,
    UnauthorizedException,
    ForbiddenException,
)

from app.exceptions.handlers import (
    resource_not_found_handler,
    bad_request_handler,
    unauthorized_handler,
    forbidden_handler,
)


#Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Hospital Management System",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Hospital Management System API"
    }


app.include_router(
    api_router,
    prefix="/api/v1"
)

app.add_exception_handler(
    ResourceNotFoundException,
    resource_not_found_handler,
)

app.add_exception_handler(
    BadRequestException,
    bad_request_handler,
)

app.add_exception_handler(
    UnauthorizedException,
    unauthorized_handler,
)

app.add_exception_handler(
    ForbiddenException,
    forbidden_handler,
)