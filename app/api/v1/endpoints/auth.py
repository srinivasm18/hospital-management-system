from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.user import UserRegister, UserLogin, Token
from app.services.user_service import UserService

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

user_service = UserService()


@router.post("/register")
def register(
    user: UserRegister,
    db: Session = Depends(get_db),
):
    result = user_service.register_user(db, user)

    return {
        "message": "User registered successfully",
        "user": result,
    }


@router.post(
    "/login",
    response_model=Token,
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    login_data = UserLogin(
        email=form_data.username,
        password=form_data.password,
    )

    return user_service.login_user(
        db,
        login_data,
    )


@router.get("/me")
def get_me(
    current_user: User = Depends(get_current_user),
):
    return current_user