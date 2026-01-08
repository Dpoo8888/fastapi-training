from datetime import timedelta
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app import db
from app.models import user
from app.repositories.user_repository import UserRepository
from app.schemas.auth import LoginRequest, RegisterRequest
from app.models.user import User
from app.core.auth import (
    authenticate_user,
    create_access_token,
    ACCESS_TOKEN_EXPIRE_MINUTES,
    get_password_hash,
)

class AuthService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    def login(self, db: Session, data: LoginRequest):
        user = authenticate_user(db, data.email, data.password)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password"
            )

        expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        token = create_access_token(
            data={
                "sub": user.email,
                "uid": user.id,
                "role": user.role,
                "username": user.username,
            },
            expires_delta=expires
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }

    def register(self, db: Session, data: RegisterRequest):
        if self.user_repo.exists_by_username(db, data.username):
            raise HTTPException(status_code=400, detail="Username already exists")

        if self.user_repo.exists_by_email(db, data.email):
            raise HTTPException(status_code=400, detail="Email already exists")
        user = User(
            username=data.username,
            email=data.email,
            password_hash=get_password_hash(data.password),  # ✅ ĐÚNG
            role="user"
        )
        return self.user_repo.create(db, user)