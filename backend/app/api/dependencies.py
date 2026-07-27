from __future__ import annotations

from fastapi import Cookie, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import decode_access_token
from app.domain.entities.user import User
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.sqlalchemy_user_repository import SqlAlchemyUserRepository

ACCESS_TOKEN_COOKIE_NAME = "access_token"


def get_current_user(
    access_token: str | None = Cookie(default=None, alias=ACCESS_TOKEN_COOKIE_NAME),
    db: Session = Depends(get_db),
) -> User:
    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED, detail="No autenticado"
    )

    if access_token is None:
        raise credentials_error

    user_id = decode_access_token(access_token)
    if user_id is None:
        raise credentials_error

    user = SqlAlchemyUserRepository(db).get_by_id(user_id)
    if user is None:
        raise credentials_error

    return user
