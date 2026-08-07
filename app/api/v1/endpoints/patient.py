from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.patient import (
    PatientCreate,
    PatientUpdate,
    PatientResponse,
)
from app.services.patient_service import PatientService
from app.api.permissions import require_roles
from app.schemas.common import ApiResponse

router = APIRouter()

patient_service = PatientService()


@router.post(
    "/",
    response_model=ApiResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_patient(
    patient: PatientCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("Admin", "Receptionist")
    ),
):
    created_patient = patient_service.create_patient(
        db,
        patient,
    )

    return ApiResponse(
        success=True,
        message="Patient created successfully.",
        data=created_patient,
    )


@router.get(
    "/",
    response_model=list[PatientResponse],
)
def get_all_patients(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    search: str | None = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return patient_service.get_all_patients(
        db,
        page,
        size,
        search,
    )


@router.get(
    "/{patient_id}",
    response_model=PatientResponse,
)
def get_patient(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return patient_service.get_patient_by_id(
        db,
        patient_id,
    )


@router.put(
    "/{patient_id}",
    response_model=PatientResponse,
)
def update_patient(
    patient_id: int,
    patient: PatientUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Admin",
            "Receptionist",
        )
    ),
):
    return patient_service.update_patient(
        db,
        patient_id,
        patient,
    )


@router.delete("/{patient_id}")
def delete_patient(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Admin",
            "Receptionist",
        )
    ),
):
    return patient_service.delete_patient(
        db,
        patient_id,
    )