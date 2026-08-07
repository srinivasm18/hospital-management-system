from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.database import Base


class Billing(Base):
    __tablename__ = "billings"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        nullable=False,
    )

    appointment_id = Column(
        Integer,
        ForeignKey("appointments.id"),
        nullable=False,
        unique=True,
    )

    consultation_fee = Column(
        Float,
        default=0,
    )

    medicine_fee = Column(
        Float,
        default=0,
    )

    lab_fee = Column(
        Float,
        default=0,
    )

    discount = Column(
        Float,
        default=0,
    )

    tax = Column(
        Float,
        default=0,
    )

    total_amount = Column(
        Float,
        default=0,
    )

    payment_status = Column(
        String,
        default="Pending",
    )

    payment_method = Column(
        String,
        nullable=True,
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    patient = relationship(
        "Patient",
        back_populates="billings",
    )

    appointment = relationship(
        "Appointment",
        back_populates="billing",
    )