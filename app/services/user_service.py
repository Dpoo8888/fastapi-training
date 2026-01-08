from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository
from app.models.user import User
from app.schemas.user import AdminCreate,  UserUpdate
from app.core.auth import get_password_hash

class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def admin_create_user(self, db: Session, data: AdminCreate):
        user = User(
        username=data.username,
        email=data.email,
        password_hash=get_password_hash(data.password),
        role=data.role
    )
        return self.repo.create(db, user)


    def get_user(self, db: Session, user_id: int):
        user = self.repo.get_by_id(db, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    def list_users(self, db: Session, limit: int, offset: int):
        return self.repo.list(db, limit, offset)

    def search_users(
        self,
        db: Session,
        username: str | None,
        email: str | None,
        limit: int,
        offset: int
    ):
        return self.repo.search(db, username, email, limit, offset)

    def update_user(self, db: Session, user_id: int, data: UserUpdate):
        user = self.get_user(db, user_id)

        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(user, field, value)

        return self.repo.update(db, user)

    def delete_user(self, db: Session, user_id: int):
        user = self.get_user(db, user_id)
        self.repo.delete(db, user)

        

    