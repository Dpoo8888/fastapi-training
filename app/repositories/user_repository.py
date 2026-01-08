from sqlalchemy.orm import Session
from app.models.user import User

class UserRepository:

    def get_by_id(self, db: Session, user_id: int) -> User | None:
        return db.query(User).filter(User.id == user_id).first()

    def get_by_username_or_email(self, db: Session, username: str, email: str):
        return db.query(User).filter(
            (User.username == username) | (User.email == email)
        ).first()

    def exists_by_username(self, db: Session, username: str) -> bool:
        return db.query(User.id).filter(User.username == username).first() is not None

    def exists_by_email(self, db: Session, email: str) -> bool:
        return db.query(User.id).filter(User.email == email).first() is not None

    def list(self, db: Session, limit: int, offset: int):
        return db.query(User).offset(offset).limit(limit).all()

    def search(
        self,
        db: Session,
        username: str | None,
        email: str | None,
        limit: int,
        offset: int
    ):
        query = db.query(User)
        if username:
            query = query.filter(User.username.ilike(f"%{username}%"))
        if email:
            query = query.filter(User.email.ilike(f"%{email}%"))
        return query.offset(offset).limit(limit).all()

    def count(self, db: Session) -> int:
        return db.query(User).count()

    def create(self, db: Session, user: User):
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    def update(self, db: Session, user: User):
        db.commit()
        db.refresh(user)
        return user

    def delete(self, db: Session, user: User):
        db.delete(user)
        db.commit()
