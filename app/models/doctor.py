from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    Integer,
    String,
)
from sqlalchemy.sql import func

from app.db.database import Base
from sqlalchemy.orm import relationship


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    first_name = Column(
        String,
        nullable=False,
    )

    last_name = Column(
        String,
        nullable=False,
    )

    email = Column(
        String,
        unique=True,
        nullable=False,
        index=True,
    )

    phone = Column(
        String,
        unique=True,
        nullable=False,
        index=True,
    )

    specialization = Column(
        String,
        nullable=False,
    )

    department = Column(
        String,
        nullable=False,
    )

    qualification = Column(
        String,
        nullable=False,
    )

    experience = Column(
        Integer,
        nullable=False,
    )

    consultation_fee = Column(
        Float,
        nullable=False,
    )

    availability = Column(
        Boolean,
        default=True,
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
    
    appointments = relationship(
    "Appointment",
    back_populates="doctor",
    cascade="all, delete-orphan",
    )
    
    medical_records = relationship(
    "MedicalRecord",
    back_populates="doctor",
    cascade="all, delete-orphan",
    )