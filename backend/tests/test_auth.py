from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import SESSION_COOKIE, create_user
from app.models import LoginSession


def sign_in(client: TestClient, username: str, password: str) -> int:
    response = client.post("/api/login", json={"username": username, "password": password})
    return response.status_code


def test_login_sets_a_session_cookie(client: TestClient, db: Session) -> None:
    create_user(db, "anna", "correct horse")

    response = client.post("/api/login", json={"username": "anna", "password": "correct horse"})

    assert response.status_code == 200
    assert response.json() == {"id": response.json()["id"], "username": "anna", "is_admin": False}
    cookie = response.headers["set-cookie"]
    assert cookie.startswith(f"{SESSION_COOKIE}=")
    assert "HttpOnly" in cookie
    assert "SameSite=lax" in cookie


def test_login_ignores_the_case_of_the_username(client: TestClient, db: Session) -> None:
    create_user(db, "Anna", "correct horse")
    assert sign_in(client, "ANNA", "correct horse") == 200


def test_wrong_password_and_unknown_user_get_the_same_error(
    client: TestClient, db: Session
) -> None:
    create_user(db, "anna", "correct horse")

    wrong_password = client.post("/api/login", json={"username": "anna", "password": "nope"})
    unknown_user = client.post("/api/login", json={"username": "bob", "password": "nope"})

    assert wrong_password.status_code == unknown_user.status_code == 401
    assert wrong_password.json() == unknown_user.json()
    assert "set-cookie" not in wrong_password.headers


def test_me_without_a_cookie_is_401(client: TestClient) -> None:
    assert client.get("/api/me").status_code == 401


def test_me_with_an_unknown_cookie_is_401(client: TestClient) -> None:
    client.cookies.set(SESSION_COOKIE, "made-up")
    assert client.get("/api/me").status_code == 401


def test_me_returns_the_signed_in_user(client: TestClient, db: Session) -> None:
    create_user(db, "anna", "correct horse", is_admin=True)
    sign_in(client, "anna", "correct horse")

    response = client.get("/api/me")

    assert response.status_code == 200
    body = response.json()
    assert body["username"] == "anna"
    assert body["is_admin"] is True
    assert "password_hash" not in body


def test_logout_ends_the_session(client: TestClient, db: Session) -> None:
    create_user(db, "anna", "correct horse")
    sign_in(client, "anna", "correct horse")
    token = client.cookies[SESSION_COOKIE]

    assert client.post("/api/logout").status_code == 204

    # The session is gone from the database, so the old cookie no longer works either
    assert db.scalar(select(LoginSession).where(LoginSession.token == token)) is None
    client.cookies.set(SESSION_COOKIE, token)
    assert client.get("/api/me").status_code == 401


def test_logout_without_a_session_is_fine(client: TestClient) -> None:
    assert client.post("/api/logout").status_code == 204
