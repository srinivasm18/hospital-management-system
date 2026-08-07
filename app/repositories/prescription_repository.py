from sqlalchemy.orm import Session

from app.models.prescription import Prescription


class PrescriptionRepository:

    def create(
        self,
        db: Session,
        prescription: Prescription,
    ):
        db.add(prescription)
        db.commit()
        db.refresh(prescription)
        return prescription

    def get_by_id(
        self,
        db: Session,
        prescription_id: int,
    ):
        return (
            db.query(Prescription)
            .filter(Prescription.id == prescription_id)
            .first()
        )

    def get_all(
        self,
        db: Session,
        page: int,
        size: int,
    ):
        return (
            db.query(Prescription)
            .offset((page - 1) * size)
            .limit(size)
            .all()
        )

    def update(self, db: Session):
        db.commit()

    def delete(
        self,
        db: Session,
        prescription: Prescription,
    ):
        db.delete(prescription)
        db.commit()