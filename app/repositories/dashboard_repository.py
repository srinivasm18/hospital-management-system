from datetime import date

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.patient import Patient
from app.models.doctor import Doctor
from app.models.appointment import Appointment


class DashboardRepository:

    def get_dashboard(self, db: Session):

        total_patients = db.query(func.count(Patient.id)).scalar()

        total_doctors = db.query(func.count(Doctor.id)).scalar()

        total_appointments = db.query(
            func.count(Appointment.id)
        ).scalar()

        today = date.today()

        today_appointments = (
            db.query(func.count(Appointment.id))
            .filter(func.date(Appointment.appointment_date) == today)
            .scalar()
        )

        return {
            "total_patients": total_patients,
            "total_doctors": total_doctors,
            "total_appointments": total_appointments,
            "today_appointments": today_appointments,
        }