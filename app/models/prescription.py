from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.database import Base


class Prescription(Base):
    __tablename__ = "prescriptions"

    id = Column(Integer, primary_key=True, index=True)

    medical_record_id = Column(
        Integer,
        ForeignKey("medical_records.id"),
        nullable=False,
    )

    medicine_name = Column(
        String,
        nullable=False,
    )

    dosage = Column(
        String,
        nullable=False,
    )

    frequency = Column(
        String,
        nullable=False,
    )

    duration = Column(
        String,
        nullable=False,
    )

    instructions = Column(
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

    medical_record = relationship(
        "MedicalRecord",
        back_populates="prescriptions",
    )