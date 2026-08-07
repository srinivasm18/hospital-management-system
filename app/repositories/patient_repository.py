from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.patient import Patient


class PatientRepository:

    def create(
        self,
        db: Session,
        patient: Patient,
    ):
        db.add(patient)
        db.commit()
        db.refresh(patient)
        return patient

    def get_all(
        self,
        db: Session,
        page: int,
        size: int,
        search: str | None = None,
    ):
        query = db.query(Patient)

        if search:
            query = query.filter(
                or_(
                    Patient.first_name.ilike(f"%{search}%"),
                    Patient.last_name.ilike(f"%{search}%"),
                    Patient.email.ilike(f"%{search}%"),
                    Patient.phone.ilike(f"%{search}%"),
                )
            )

        return (
            query
            .offset((page - 1) * size)
            .limit(size)
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        patient_id: int,
    ):
        return (
            db.query(Patient)
            .filter(Patient.id == patient_id)
            .first()
        )

    def update(
        self,
        db: Session,
        patient: Patient,
    ):
        db.commit()
        db.refresh(patient)
        return patient

    def delete(
        self,
        db: Session,
        patient: Patient,
    ):
        db.delete(patient)
        db.commit()

    def get_by_email(
        self,
        db: Session,
        email: str,
    ):
        return (
            db.query(Patient)
            .filter(Patient.email == email)
            .first()
        )

    def get_by_phone(
        self,
        db: Session,
        phone: str,
    ):
        return (
            db.query(Patient)
            .filter(Patient.phone == phone)
            .first()
        )