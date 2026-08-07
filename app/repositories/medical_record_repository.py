from sqlalchemy.orm import Session

from app.models.medical_record import MedicalRecord


class MedicalRecordRepository:

    def create(
        self,
        db: Session,
        medical_record: MedicalRecord,
    ):
        db.add(medical_record)
        db.commit()
        db.refresh(medical_record)
        return medical_record

    def get_by_id(
        self,
        db: Session,
        record_id: int,
    ):
        return (
            db.query(MedicalRecord)
            .filter(MedicalRecord.id == record_id)
            .first()
        )

    def get_by_appointment(
        self,
        db: Session,
        appointment_id: int,
    ):
        return (
            db.query(MedicalRecord)
            .filter(
                MedicalRecord.appointment_id == appointment_id
            )
            .first()
        )

    def get_all(
        self,
        db: Session,
        page: int,
        size: int,
    ):
        return (
            db.query(MedicalRecord)
            .offset((page - 1) * size)
            .limit(size)
            .all()
        )

    def update(self, db: Session):
        db.commit()

    def delete(
        self,
        db: Session,
        medical_record: MedicalRecord,
    ):
        db.delete(medical_record)
        db.commit()