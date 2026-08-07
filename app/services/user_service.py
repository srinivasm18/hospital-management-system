from sqlalchemy.orm import Session

from fastapi import HTTPException

from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserRegister, UserLogin, Token
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
)


class UserService:

    def __init__(self):
        self.user_repository = UserRepository()

    def register_user(self, db: Session, user_data: UserRegister):

        existing_user = self.user_repository.get_by_email(
            db,
            user_data.email
        )

        if existing_user:
            raise HTTPException(status_code=400, detail="Email already registered")

        new_user = User(
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            email=user_data.email,
            password_hash=hash_password(user_data.password),
            role=user_data.role,
        )

        return self.user_repository.create(db, new_user)

    def login_user(self, db: Session, login_data: UserLogin) -> Token:

        user = self.user_repository.get_by_email(
            db,
            login_data.email,
        )

        if not user:
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password",
            )

        if not verify_password(
            login_data.password,
            user.password_hash,
        ):
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password",
            )

        access_token = create_access_token(
            data={"sub": user.email}
        )

        return Token(
            access_token=access_token,
            token_type="bearer",
        )
        
        # user = User(
        #     email=user_create.email,
        #     password=hash_password(user_create.password),
        #     role=user_create.role,
        # )