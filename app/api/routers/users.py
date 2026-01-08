from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.user import UserOut, UserUpdate, AdminCreate
from app.services.user_service import UserService
from app.core.auth import require_role
from app.core.dependencies import get_user_service, require_self_or_admin
from app.models.user import User

router = APIRouter(prefix="/users", tags=["Users"])

# ===================== CREATE (ADMIN) =====================
@router.post(
    "/",
    response_model=UserOut,
    dependencies=[Depends(require_role("admin"))]
)
def admin_create_user(
    data: AdminCreate,
    db: Session = Depends(get_db),
    service: UserService = Depends(get_user_service),
):
    return service.admin_create_user(db, data)


# ===================== LIST (ADMIN) =====================
@router.get(
    "/",
    response_model=list[UserOut],
    dependencies=[Depends(require_role("admin"))]
)
def list_users(
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    service: UserService = Depends(get_user_service),
):
    return service.list_users(db, limit, offset)


# ===================== SEARCH =====================
@router.get("/search", response_model=list[UserOut])
def search_users(
    username: str | None = Query(None),
    email: str | None = Query(None),
    limit: int = Query(10),
    offset: int = Query(0),
    db: Session = Depends(get_db),
    service: UserService = Depends(get_user_service),
):
    return service.search_users(db, username, email, limit, offset)


# ===================== GET ONE =====================
@router.get("/{user_id}", response_model=UserOut)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    service: UserService = Depends(get_user_service),
):
    return service.get_user(db, user_id)


# ===================== UPDATE (SELF OR ADMIN) =====================
@router.patch(
    "/{user_id}",
    response_model=UserOut,
)
def update_user(
    user_id: int,
    data: UserUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(require_self_or_admin),
    service: UserService = Depends(get_user_service),
):
    return service.update_user(db, user_id, data)


# ===================== DELETE (ADMIN) =====================
@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_role("admin"))]
)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    service: UserService = Depends(get_user_service),
):
    service.delete_user(db, user_id)
    return None
