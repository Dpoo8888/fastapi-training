from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.post import Post
from app.models.user import User
from app.schemas.post import PostCreate, PostUpdate

class PostService:

    def create(self, db: Session, data: PostCreate, user: User):
        post = Post(
            title=data.title,
            content=data.content,
            user_id=user.id
        )
        db.add(post)
        db.commit()
        db.refresh(post)
        return post

    def list(self, db: Session, limit: int, offset: int):
        return db.query(Post).offset(offset).limit(limit).all()

    def get(self, db: Session, post_id: int):
        post = db.query(Post).filter(Post.id == post_id).first()
        if not post:
            raise HTTPException(status_code=404, detail="Post not found")
        return post

    def update(self, db: Session, post_id: int, data: PostUpdate, user: User):
        post = self.get(db, post_id)

        if post.user_id != user.id and user.role != "admin":
            raise HTTPException(status_code=403, detail="Permission denied")

        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(post, field, value)

        db.commit()
        db.refresh(post)
        return post

    def delete(self, db: Session, post_id: int, user: User):
        post = self.get(db, post_id)

        if post.user_id != user.id and user.role != "admin":
            raise HTTPException(status_code=403, detail="Permission denied")

        db.delete(post)
        db.commit()
