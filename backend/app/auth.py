"""Sign-in: password hashing, sessions, and the `CurrentUser` dependency.

A route that needs a signed-in user takes `CurrentUser`; it answers 401 when nobody is signed in:

    from app.auth import CurrentUser

    @api.get("/things")
    def list_things(user: CurrentUser, db: SessionDep) -> list[ThingOut]:
        ...  # only this user's things
"""

import secrets
from datetime import UTC, datetime, timedelta
from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import APIKeyCookie
from pwdlib import PasswordHash
from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.db import SessionDep
from app.models import LoginSession, User

SESSION_COOKIE = "session"
SESSION_LIFETIME = timedelta(days=30)

# Argon2, with the library's recommended settings
_hasher = PasswordHash.recommended()
# Checked against when the username is unknown, so that answer takes as long as a wrong password
_DUMMY_HASH = _hasher.hash("not a real password")


def hash_password(password: str) -> str:
    return _hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return _hasher.verify(password, password_hash)


def normalize_username(username: str) -> str:
    return username.strip().lower()


def find_user(db: Session, username: str) -> User | None:
    return db.scalar(select(User).where(User.username == normalize_username(username)))


def create_user(db: Session, username: str, password: str, *, is_admin: bool = False) -> User:
    user = User(
        username=normalize_username(username),
        password_hash=hash_password(password),
        is_admin=is_admin,
    )
    db.add(user)
    db.commit()
    return user


def authenticate(db: Session, username: str, password: str) -> User | None:
    """The user if the password is right; None for a wrong password or an unknown user alike."""
    user = find_user(db, username)
    if user is None:
        verify_password(password, _DUMMY_HASH)
        return None
    return user if verify_password(password, user.password_hash) else None


def start_session(db: Session, user: User) -> LoginSession:
    session = LoginSession(
        token=secrets.token_urlsafe(32),
        user_id=user.id,
        expires_at=datetime.now(UTC) + SESSION_LIFETIME,
    )
    db.add(session)
    db.commit()
    return session


def end_session(db: Session, token: str) -> None:
    db.execute(delete(LoginSession).where(LoginSession.token == token))
    db.commit()


# Reads the cookie, and shows the scheme in the API docs. We raise the 401 ourselves.
session_cookie = APIKeyCookie(name=SESSION_COOKIE, auto_error=False)
SessionToken = Annotated[str | None, Depends(session_cookie)]


def get_current_user(db: SessionDep, token: SessionToken) -> User:
    user = None
    if token:
        user = db.scalar(
            select(User)
            .join(LoginSession, LoginSession.user_id == User.id)
            .where(LoginSession.token == token, LoginSession.expires_at > datetime.now(UTC))
        )
    if user is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Not signed in")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]
