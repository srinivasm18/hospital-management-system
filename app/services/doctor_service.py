from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.doctor import Doctor
from app.repositories.doctor_repository import DoctorRepository
from app.schemas.doctor import DoctorCreate, DoctorUpdate


class DoctorService:

    def __init__(self):
        self.repository = DoctorRepository()

    def create_doctor(self, db: Session, doctor: DoctorCreate):

        if self.repository.get_by_email(db, doctor.email):
            raise HTTPException(
                status_code=400,
                detail="Doctor email already exists."
            )

        if self.repository.get_by_phone(db, doctor.phone):
            raise HTTPException(
                status_code=400,
                detail="Doctor phone already exists."
            )

        new_doctor = Doctor(**doctor.model_dump())

        return self.repository.create(db, new_doctor)

    def get_all_doctors(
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

    def get_doctor(
        self,
        db: Session,
        doctor_id: int,
    ):
        doctor = self.repository.get_by_id(
            db,
            doctor_id,
        )

        if not doctor:
            raise HTTPException(
                status_code=404,
                detail="Doctor not found."
            )

        return doctor

    def update_doctor(
        self,
        db: Session,
        doctor_id: int,
        doctor_update: DoctorUpdate,
    ):

        doctor = self.repository.get_by_id(
            db,
            doctor_id,
        )

        if not doctor:
            raise HTTPException(
                status_code=404,
                detail="Doctor not found."
            )

        if (
            doctor_update.email
            and doctor_update.email != doctor.email
        ):
            if self.repository.get_by_email(db, doctor_update.email):
                raise HTTPException(
                    status_code=400,
                    detail="Doctor email already exists."
                )

        if (
            doctor_update.phone
            and doctor_update.phone != doctor.phone
        ):
            if self.repository.get_by_phone(db, doctor_update.phone):
                raise HTTPException(
                    status_code=400,
                    detail="Doctor phone already exists."
                )

        update_data = doctor_update.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(doctor, key, value)

        self.repository.update(db)

        return doctor

    def delete_doctor(
        self,
        db: Session,
        doctor_id: int,
    ):

        doctor = self.repository.get_by_id(
            db,
            doctor_id,
        )

        if not doctor:
            raise HTTPException(
                status_code=404,
                detail="Doctor not found."
            )

        self.repository.delete(db, doctor)

        return {
            "message": "Doctor deleted successfully."
        }