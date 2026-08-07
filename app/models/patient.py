from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.db.database import Base
from sqlalchemy.orm import relationship


class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)

    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)

    age = Column(Integer, nullable=False)

    gender = Column(String(10), nullable=False)

    phone = Column(String(15), unique=True)

    email = Column(String(100), unique=True)

    address = Column(String(255))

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
    back_populates="patient",
    cascade="all, delete-orphan",
    )
    
    medical_records = relationship(
    "MedicalRecord",
    back_populates="patient",
    cascade="all, delete-orphan",
    )
    
    billings = relationship(
    "Billing",
    back_populates="patient",
    cascade="all, delete-orphan",
)