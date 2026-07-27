from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.api.dependencies import ACCESS_TOKEN_COOKIE_NAME, get_current_user
from app.api.schemas.auth import (
    ChangePasswordRequest,
    LoginRequest,
    SignupRequest,
    UserResponse,
)
from app.application.exceptions import (
    EmailAlreadyExistsError,
    InvalidCredentialsError,
    UsernameAlreadyExistsError,
)
from app.application.use_cases.authenticate_user import AuthenticateUserUseCase
from app.application.use_cases.change_password import ChangePasswordUseCase
from app.application.use_cases.register_user import RegisterUserUseCase
from app.core.config import settings
from app.core.security import create_access_token
from app.domain.entities.user import User
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.sqlalchemy_category_repository import (
    SqlAlchemyCategoryRepository,
)
from app.infrastructure.repositories.sqlalchemy_user_repository import SqlAlchemyUserRepository

router = APIRouter(prefix="/auth", tags=["auth"])

_COOKIE_MAX_AGE_SECONDS = settings.jwt_expiration_minutes * 60


def _set_auth_cookie(response: Response, user_id) -> None:
    token = create_access_token(user_id)
    response.set_cookie(
        key=ACCESS_TOKEN_COOKIE_NAME,
        value=token,
        httponly=True,
        secure=settings.cookie_secure,
        samesite=settings.cookie_samesite,
        max_age=_COOKIE_MAX_AGE_SECONDS,
    )


@router.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def signup(payload: SignupRequest, response: Response, db: Session = Depends(get_db)):
    use_case = RegisterUserUseCase(
        SqlAlchemyUserRepository(db), SqlAlchemyCategoryRepository(db)
    )
    try:
        user = use_case.execute(payload.username, payload.email, payload.password)
    except UsernameAlreadyExistsError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="El usuario ya existe")
    except EmailAlreadyExistsError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="El email ya existe")

    db.commit()
    _set_auth_cookie(response, user.id)
    return user


@router.post("/login", response_model=UserResponse)
def login(payload: LoginRequest, response: Response, db: Session = Depends(get_db)):
    use_case = AuthenticateUserUseCase(SqlAlchemyUserRepository(db))
    try:
        user = use_case.execute(payload.identifier, payload.password)
    except InvalidCredentialsError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario/email o contraseña incorrectos",
        )

    _set_auth_cookie(response, user.id)
    return user


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(response: Response):
    response.delete_cookie(
        ACCESS_TOKEN_COOKIE_NAME,
        secure=settings.cookie_secure,
        samesite=settings.cookie_samesite,
    )


@router.get("/me", response_model=UserResponse)
def me(current_user: User = Depends(get_current_user)):
    return current_user


@router.post("/change-password", status_code=status.HTTP_204_NO_CONTENT)
def change_password(
    payload: ChangePasswordRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    use_case = ChangePasswordUseCase(SqlAlchemyUserRepository(db))
    try:
        use_case.execute(current_user.id, payload.current_password, payload.new_password)
    except InvalidCredentialsError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="La contraseña actual es incorrecta",
        )

    db.commit()
