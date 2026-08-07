from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.prescription import (
    PrescriptionCreate,
    PrescriptionUpdate,
    PrescriptionResponse,
)
from app.services.prescription_service import PrescriptionService
from app.api.permissions import require_roles

router = APIRouter()

prescription_service = PrescriptionService()


@router.post(
    "/",
    response_model=PrescriptionResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_prescription(
    prescription: PrescriptionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("Doctor")),
):
    return prescription_service.create_prescription(
        db,
        prescription,
    )


@router.get(
    "/",
    response_model=list[PrescriptionResponse],
)
def get_all_prescriptions(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return prescription_service.get_all_prescriptions(
        db,
        page,
        size,
    )


@router.get(
    "/{prescription_id}",
    response_model=PrescriptionResponse,
)
def get_prescription(
    prescription_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return prescription_service.get_prescription(
        db,
        prescription_id,
    )


# @router.delete("/{doctor_id}")
# def delete_doctor(
#     doctor_id: int,
#     db: Session = Depends(get_db),
#     current_user: User = Depends(
#         require_roles("Admin")
#     ),
# ):
#     return doctor_service.delete_doctor(
#         db,
#         doctor_id,
#     )

@router.put(
    "/{prescription_id}",
    response_model=PrescriptionResponse,
)
def update_prescription(
    prescription_id: int,
    prescription: PrescriptionUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("Doctor")
    ),
):
    return prescription_service.update_prescription(
        db,
        prescription_id,
        prescription,
    )


@router.delete("/{prescription_id}")
def delete_prescription(
    prescription_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("Doctor")
    ),
):
    return prescription_service.delete_prescription(
        db,
        prescription_id,
    )