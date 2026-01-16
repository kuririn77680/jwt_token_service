from fastapi import APIRouter, status
from uuid import UUID
from ..database.core import DbSession
from . import model
from . import service
from ..auth.service import Current_user


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)

@router.get("/me", response_model=model.UserResponse)
def get_current_user(current_user: Current_user, db: DbSession):
    return service.get_user_by_id(db, current_user.get_uuid())


@router.get("/change-password", status_code=status.HTTP_200_OK)
def change_password(password_change: model.PasswordChange, db: DbSession, current_user: Current_user):
    service.change_password(db, current_user.get_uuid(), password_change)