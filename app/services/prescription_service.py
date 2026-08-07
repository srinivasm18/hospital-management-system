from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.prescription import Prescription
from app.repositories.prescription_repository import PrescriptionRepository
from app.repositories.medical_record_repository import (
    MedicalRecordRepository,
)
from app.schemas.prescription import (
    PrescriptionCreate,
    PrescriptionUpdate,
)


class PrescriptionService:

    def __init__(self):
        self.repository = PrescriptionRepository()
        self.medical_record_repository = MedicalRecordRepository()

    def create_prescription(
        self,
        db: Session,
        prescription: PrescriptionCreate,
    ):

        medical_record = self.medical_record_repository.get_by_id(
            db,
            prescription.medical_record_id,
        )

        if not medical_record:
            raise HTTPException(
                status_code=404,
                detail="Medical record not found.",
            )

        new_prescription = Prescription(
            **prescription.model_dump()
        )

        return self.repository.create(
            db,
            new_prescription,
        )

    def get_all_prescriptions(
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

    def get_prescription(
        self,
        db: Session,
        prescription_id: int,
    ):
        prescription = self.repository.get_by_id(
            db,
            prescription_id,
        )

        if not prescription:
            raise HTTPException(
                status_code=404,
                detail="Prescription not found.",
            )

        return prescription

    def update_prescription(
        self,
        db: Session,
        prescription_id: int,
        prescription_update: PrescriptionUpdate,
    ):
        prescription = self.repository.get_by_id(
            db,
            prescription_id,
        )

        if not prescription:
            raise HTTPException(
                status_code=404,
                detail="Prescription not found.",
            )

        update_data = prescription_update.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(prescription, key, value)

        self.repository.update(db)

        return prescription

    def delete_prescription(
        self,
        db: Session,
        prescription_id: int,
    ):
        prescription = self.repository.get_by_id(
            db,
            prescription_id,
        )

        if not prescription:
            raise HTTPException(
                status_code=404,
                detail="Prescription not found.",
            )

        self.repository.delete(
            db,
            prescription,
        )

        return {
            "message": "Prescription deleted successfully."
        }