from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.medical_record import MedicalRecord
from app.repositories.medical_record_repository import MedicalRecordRepository
from app.repositories.patient_repository import PatientRepository
from app.repositories.doctor_repository import DoctorRepository
from app.repositories.appointment_repository import AppointmentRepository
from app.schemas.medical_record import (
    MedicalRecordCreate,
    MedicalRecordUpdate,
)


class MedicalRecordService:

    def __init__(self):
        self.repository = MedicalRecordRepository()
        self.patient_repository = PatientRepository()
        self.doctor_repository = DoctorRepository()
        self.appointment_repository = AppointmentRepository()

    def create_record(
        self,
        db: Session,
        record: MedicalRecordCreate,
    ):

        if not self.patient_repository.get_by_id(
            db,
            record.patient_id,
        ):
            raise HTTPException(
                status_code=404,
                detail="Patient not found.",
            )

        if not self.doctor_repository.get_by_id(
            db,
            record.doctor_id,
        ):
            raise HTTPException(
                status_code=404,
                detail="Doctor not found.",
            )

        if not self.appointment_repository.get_by_id(
            db,
            record.appointment_id,
        ):
            raise HTTPException(
                status_code=404,
                detail="Appointment not found.",
            )

        if self.repository.get_by_appointment(
            db,
            record.appointment_id,
        ):
            raise HTTPException(
                status_code=400,
                detail="Medical record already exists for this appointment.",
            )

        medical_record = MedicalRecord(
            **record.model_dump()
        )

        return self.repository.create(
            db,
            medical_record,
        )

    def get_all_records(
        self,
        db: Session,
        page: int,
        size: int,
    ):
        return self.repository.get_all(
            db,
            page,
            size,
        )

    def get_record(
        self,
        db: Session,
        record_id: int,
    ):
        record = self.repository.get_by_id(
            db,
            record_id,
        )

        if not record:
            raise HTTPException(
                status_code=404,
                detail="Medical record not found.",
            )

        return record

    def update_record(
        self,
        db: Session,
        record_id: int,
        record_update: MedicalRecordUpdate,
    ):
        record = self.repository.get_by_id(
            db,
            record_id,
        )

        if not record:
            raise HTTPException(
                status_code=404,
                detail="Medical record not found.",
            )

        update_data = record_update.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(record, key, value)

        self.repository.update(db)

        return record

    def delete_record(
        self,
        db: Session,
        record_id: int,
    ):
        record = self.repository.get_by_id(
            db,
            record_id,
        )

        if not record:
            raise HTTPException(
                status_code=404,
                detail="Medical record not found.",
            )

        self.repository.delete(
            db,
            record,
        )

        return {
            "message": "Medical record deleted successfully."
        }