from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.appointment import Appointment
from app.repositories.appointment_repository import AppointmentRepository
from app.repositories.patient_repository import PatientRepository
from app.repositories.doctor_repository import DoctorRepository
from app.schemas.appointment import (
    AppointmentCreate,
    AppointmentUpdate,
)


class AppointmentService:

    def __init__(self):
        self.repository = AppointmentRepository()
        self.patient_repository = PatientRepository()
        self.doctor_repository = DoctorRepository()

    def create_appointment(
        self,
        db: Session,
        appointment: AppointmentCreate,
    ):

        patient = self.patient_repository.get_by_id(
            db,
            appointment.patient_id,
        )

        if not patient:
            raise HTTPException(
                status_code=404,
                detail="Patient not found."
            )

        doctor = self.doctor_repository.get_by_id(
            db,
            appointment.doctor_id,
        )

        if not doctor:
            raise HTTPException(
                status_code=404,
                detail="Doctor not found."
            )

        new_appointment = Appointment(
            **appointment.model_dump()
        )

        return self.repository.create(
            db,
            new_appointment,
        )

    def get_all_appointments(
        self,
        db: Session,
        page: int,
        size: int,
        search: str | None = None,
    ):
        return self.repository.get_all(
            db,
            page,
            size,
            search,
        )

    def get_appointment(
        self,
        db: Session,
        appointment_id: int,
    ):
        appointment = self.repository.get_by_id(
            db,
            appointment_id,
        )

        if not appointment:
            raise HTTPException(
                status_code=404,
                detail="Appointment not found."
            )

        return appointment

    def update_appointment(
        self,
        db: Session,
        appointment_id: int,
        appointment_update: AppointmentUpdate,
    ):

        appointment = self.repository.get_by_id(
            db,
            appointment_id,
        )

        if not appointment:
            raise HTTPException(
                status_code=404,
                detail="Appointment not found."
            )

        update_data = appointment_update.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                appointment,
                key,
                value,
            )

        self.repository.update(db)

        return appointment

    def delete_appointment(
        self,
        db: Session,
        appointment_id: int,
    ):

        appointment = self.repository.get_by_id(
            db,
            appointment_id,
        )

        if not appointment:
            raise HTTPException(
                status_code=404,
                detail="Appointment not found."
            )

        self.repository.delete(
            db,
            appointment,
        )

        return {
            "message": "Appointment deleted successfully."
        }