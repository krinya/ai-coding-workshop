"""FastAPI entry point. Every route lives under /api so the frontend proxy can forward it."""

from fastapi import APIRouter, FastAPI, HTTPException, Response, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.routing import APIRoute
from pydantic import BaseModel, ConfigDict

from app.auth import (
    SESSION_COOKIE,
    SESSION_LIFETIME,
    CurrentUser,
    SessionToken,
    authenticate,
    end_session,
    start_session,
)
from app.config import settings
from app.db import SessionDep, database_is_up


def operation_id(route: APIRoute) -> str:
    """Name each operation after its function, which keeps the generated frontend types readable."""
    return route.name


app = FastAPI(title=settings.app_name, generate_unique_id_function=operation_id)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api = APIRouter(prefix="/api")


class Health(BaseModel):
    status: str
    environment: str
    database: bool
    # Which integrations have a key in .env — never the key itself
    llm_configured: bool
    email_configured: bool


@api.get("/health")
def health() -> Health:
    return Health(
        status="ok",
        environment=settings.environment,
        database=database_is_up(),
        llm_configured=settings.llm_api_key is not None,
        email_configured=settings.resend_api_key is not None,
    )


class LoginRequest(BaseModel):
    username: str
    password: str


class UserOut(BaseModel):
    """A user as the API shows it — never with the password hash."""

    model_config = ConfigDict(from_attributes=True)  # build it from a `User` row

    id: int
    username: str
    is_admin: bool


@api.post("/login", responses={401: {"description": "Wrong username or password"}})
def login(body: LoginRequest, db: SessionDep, response: Response) -> UserOut:
    user = authenticate(db, body.username, body.password)
    if user is None:
        # The same answer for an unknown user and a wrong password, so nobody can probe usernames
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Wrong username or password")
    session = start_session(db, user)
    response.set_cookie(
        SESSION_COOKIE,
        session.token,
        max_age=int(SESSION_LIFETIME.total_seconds()),
        httponly=True,  # JavaScript in the page cannot read it
        samesite="lax",
        secure=settings.session_cookie_secure,
    )
    return UserOut.model_validate(user)


@api.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(db: SessionDep, token: SessionToken, response: Response) -> None:
    if token:
        end_session(db, token)
    response.delete_cookie(SESSION_COOKIE, httponly=True, samesite="lax")


@api.get("/me", responses={401: {"description": "Not signed in"}})
def me(user: CurrentUser) -> UserOut:
    return UserOut.model_validate(user)


app.include_router(api)
