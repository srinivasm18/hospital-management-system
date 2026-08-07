from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
)
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.db.database import Base


class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        nullable=False,
    )

    doctor_id = Column(
        Integer,
        ForeignKey("doctors.id"),
        nullable=False,
    )

    appointment_date = Column(
        DateTime,
        nullable=False,
    )

    reason = Column(
        String,
        nullable=False,
    )

    status = Column(
        String,
        default="Scheduled",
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
    back_populates="appointments",
    )

    doctor = relationship(
        "Doctor",
        back_populates="appointments",
    )
    
    medical_record = relationship(
    "MedicalRecord",
    back_populates="appointment",
    uselist=False,
    cascade="all, delete-orphan",
    )
    
    billing = relationship(
    "Billing",
    back_populates="appointment",
    uselist=False,
    cascade="all, delete-orphan",
)