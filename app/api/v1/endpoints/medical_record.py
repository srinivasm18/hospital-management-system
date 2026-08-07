from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.medical_record import (
    MedicalRecordCreate,
    MedicalRecordUpdate,
    MedicalRecordResponse,
)
from app.services.medical_record_service import MedicalRecordService
from app.api.permissions import require_roles

router = APIRouter()

medical_record_service = MedicalRecordService()


@router.post(
    "/",
    response_model=MedicalRecordResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_medical_record(
    medical_record: MedicalRecordCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("Doctor")),
):
    return medical_record_service.create_record(
        db,
        medical_record,
    )


@router.get(
    "/",
    response_model=list[MedicalRecordResponse],
)
def get_all_medical_records(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return medical_record_service.get_all_records(
        db,
        page,
        size,
    )


@router.get(
    "/{record_id}",
    response_model=MedicalRecordResponse,
)
def get_medical_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return medical_record_service.get_record(
        db,
        record_id,
    )


@router.put(
    "/{record_id}",
    response_model=MedicalRecordResponse,
)
def update_medical_record(
    record_id: int,
    medical_record: MedicalRecordUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return medical_record_service.update_record(
        db,
        record_id,
        medical_record,
    )


@router.delete("/{record_id}")
def delete_medical_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return medical_record_service.delete_record(
        db,
        record_id,
    )