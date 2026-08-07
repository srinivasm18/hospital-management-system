from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.appointment import Appointment


class AppointmentRepository:

    def create(self, db: Session, appointment: Appointment):
        db.add(appointment)
        db.commit()
        db.refresh(appointment)
        return appointment

    def get_by_id(self, db: Session, appointment_id: int):
        return (
            db.query(Appointment)
            .filter(Appointment.id == appointment_id)
            .first()
        )

    def get_all(
        self,
        db: Session,
        page: int,
        size: int,
        search: str | None = None,
    ):
        query = db.query(Appointment)

        if search:
            query = query.filter(
                or_(
                    Appointment.reason.ilike(f"%{search}%"),
                    Appointment.status.ilike(f"%{search}%"),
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

    def delete(self, db: Session, appointment: Appointment):
        db.delete(appointment)
        db.commit()