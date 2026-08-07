from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.doctor import (
    DoctorCreate,
    DoctorUpdate,
    DoctorResponse,
)
from app.services.doctor_service import DoctorService
from app.api.permissions import require_roles
from app.models.user import UserRole

router = APIRouter()

doctor_service = DoctorService()


@router.post(
    "/",
    response_model=DoctorResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_doctor(
    doctor: DoctorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.ADMIN)
    ),
):
    return doctor_service.create_doctor(
        db,
        doctor,
    )


@router.get(
    "/",
    response_model=list[DoctorResponse],
)
def get_all_doctors(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    search: str | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return doctor_service.get_all_doctors(
        db,
        page,
        size,
        search,
    )

    

@router.put(
    "/{doctor_id}",
    response_model=DoctorResponse,
)
def update_doctor(
    doctor_id: int,
    doctor: DoctorUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.ADMIN)
    ),
):
    return doctor_service.update_doctor(
        db,
        doctor_id,
        doctor,
    )


# @router.put(
#     "/{doctor_id}",
#     response_model=DoctorResponse,
# )
# def update_doctor(
#     doctor_id: int,
#     doctor: DoctorUpdate,
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_user),
# ):
#     return doctor_service.update_doctor(
#         db,
#         doctor_id,
#         doctor,
#     )


@router.delete("/{doctor_id}")
def delete_doctor(
    doctor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.ADMIN)
    ),
):
    return doctor_service.delete_doctor(
        db,
        doctor_id,
    )