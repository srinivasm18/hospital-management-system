from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.doctor import Doctor


class DoctorRepository:

    def create(self, db: Session, doctor: Doctor):
        db.add(doctor)
        db.commit()
        db.refresh(doctor)
        return doctor

    def get_by_id(self, db: Session, doctor_id: int):
        return (
            db.query(Doctor)
            .filter(Doctor.id == doctor_id)
            .first()
        )

    def get_by_email(self, db: Session, email: str):
        return (
            db.query(Doctor)
            .filter(Doctor.email == email)
            .first()
        )

    def get_by_phone(self, db: Session, phone: str):
        return (
            db.query(Doctor)
            .filter(Doctor.phone == phone)
            .first()
        )

    def get_all(
        self,
        db: Session,
        page: int,
        size: int,
        search: str | None = None,
    ):
        query = db.query(Doctor)

        if search:
            query = query.filter(
                or_(
                    Doctor.first_name.ilike(f"%{search}%"),
                    Doctor.last_name.ilike(f"%{search}%"),
                    Doctor.email.ilike(f"%{search}%"),
                    Doctor.phone.ilike(f"%{search}%"),
                    Doctor.specialization.ilike(f"%{search}%"),
                    Doctor.department.ilike(f"%{search}%"),
                )
            )

        return (
            query
            .offset((page - 1) * size)
            .limit(size)
            .all()
        )

    def update(self, db: Session):
        db.commit()

    def delete(self, db: Session, doctor: Doctor):
        db.delete(doctor)
        db.commit()