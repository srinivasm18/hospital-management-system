from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.patient import Patient
from app.repositories.patient_repository import PatientRepository
from app.schemas.patient import PatientCreate, PatientUpdate
from app.exceptions.custom_exceptions import ResourceNotFoundException
from app.core.logger import logger


class PatientService:

    def __init__(self):
        self.patient_repository = PatientRepository()

    def create_patient(
        self,
        db: Session,
        patient_data: PatientCreate,
    ):

        existing_email = self.patient_repository.get_by_email(
            db,
            patient_data.email,
        )

        if existing_email:
            raise HTTPException(
                status_code=409,
                detail="Email already exists",
            )

        existing_phone = self.patient_repository.get_by_phone(
            db,
            patient_data.phone,
        )

        if existing_phone:
            raise HTTPException(
                status_code=409,
                detail="Phone number already exists",
            )

        patient = Patient(
            first_name=patient_data.first_name,
            last_name=patient_data.last_name,
            age=patient_data.age,
            gender=patient_data.gender,
            phone=patient_data.phone,
            email=patient_data.email,
            address=patient_data.address,
        )

        return self.patient_repository.create(
            db,
            patient,
        )

    def get_all_patients(
        self,
        db: Session,
        page: int,
        size: int,
        search: str | None = None,
    ):
        return self.patient_repository.get_all(
            db,
            page,
            size,
            search,
        )

    def get_patient_by_id(
        self,
        db: Session,
        patient_id: int,
    ):
        patient = self.patient_repository.get_by_id(
            db,
            patient_id,
        )

        if not patient:
            raise ResourceNotFoundException(
                "Patient not found."
        )
        return patient

    def update_patient(
        self,
        db: Session,
        patient_id: int,
        patient_data: PatientUpdate,
    ):
        patient = self.get_patient_by_id(
            db,
            patient_id,
        )

        update_data = patient_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(patient, key, value)

        return self.patient_repository.update(
            db,
            patient,
        )

    def delete_patient(
        self,
        db: Session,
        patient_id: int,
    ):
        patient = self.get_patient_by_id(
            db,
            patient_id,
        )

        self.patient_repository.delete(
            db,
            patient,
        )

        return {
            "message": "Patient deleted successfully"
        }