from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey,
)
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.db.database import Base


class MedicalRecord(Base):
    __tablename__ = "medical_records"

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

    appointment_id = Column(
        Integer,
        ForeignKey("appointments.id"),
        nullable=False,
        unique=True,
    )

    diagnosis = Column(
        String,
        nullable=False,
    )

    symptoms = Column(
        Text,
        nullable=False,
    )

    treatment = Column(
        Text,
        nullable=False,
    )

    notes = Column(
        Text,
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
        back_populates="medical_records",
    )

    doctor = relationship(
        "Doctor",
        back_populates="medical_records",
    )

    appointment = relationship(
        "Appointment",
        back_populates="medical_record",
    )
    
    
    prescriptions = relationship(
    "Prescription",
    back_populates="medical_record",
    cascade="all, delete-orphan",
    )