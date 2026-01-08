from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.models.post import Post
from app.db.database import get_db
from app.schemas.post import PostCreate, PostUpdate, PostOut
from app.core.auth import get_current_user
from app.core.dependencies import get_post_service
from app.services.post_service import PostService
from app.models.user import User
from app.core.dependencies import require_post_owner_or_admin


router = APIRouter(prefix="/posts", tags=["Posts"])

# ================= CREATE =================
@router.post("/", response_model=PostOut, status_code=201)
def create_post(
    data: PostCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    post = Post(
        title=data.title,
        content=data.content,
        user_id=current_user.id,
    )
    db.add(post)
    db.commit()
    db.refresh(post)
    return post

# ================= LIST =================
@router.get("/", response_model=list[PostOut])
def list_posts(
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    service: PostService = Depends(get_post_service),
):
    return service.list(db, limit, offset)

# ================= GET ONE =================
@router.get("/{post_id}", response_model=PostOut)
def get_post(
    post_id: int,
    db: Session = Depends(get_db),
    service: PostService = Depends(get_post_service),
):
    return service.get(db, post_id)

# ================= UPDATE =================
@router.put("/{post_id}", response_model=PostOut)
def update_post(
    post: Post = Depends(require_post_owner_or_admin),
    data: PostUpdate = Depends(),
    db: Session = Depends(get_db),
):
    if data.title is not None:
        post.title = data.title
    if data.content is not None:
        post.content = data.content

    db.commit()
    db.refresh(post)
    return post

# ================= DELETE =================
@router.delete("/{post_id}", status_code=204)
def delete_post(
    post: Post = Depends(require_post_owner_or_admin),
    db: Session = Depends(get_db),
):
    db.delete(post)
    db.commit()
