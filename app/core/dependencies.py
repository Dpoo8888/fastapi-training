from app.repositories.user_repository import UserRepository
from app.services.auth_service import AuthService
from app.services.user_service import UserService
from fastapi import Depends, HTTPException, status
from app.core.auth import get_current_user
from app.models.user import User
from app.services.post_service import PostService
from app.db.database import get_db
from sqlalchemy.orm import Session
from app.models.post import Post


def get_user_service():
    return UserService(UserRepository())
def get_auth_service():
    return AuthService(UserRepository())
def get_post_service():
    return PostService()
def require_self_or_admin(user_id: int):
    def wrapper(current_user: User = Depends(get_current_user)):
        if current_user.role == "admin":
            return current_user

        if current_user.id != user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions"
            )
        return current_user

    return wrapper


def require_post_owner_or_admin(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    if current_user.role == "admin":
        return post

    if post.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed")

    return post
