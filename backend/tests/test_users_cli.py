import pytest
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import verify_password
from app.models import User
from app.users import run


def printed_password(output: str) -> str:
    """The CLI prints the new password on a line of its own: `Password: <password>`."""
    for line in output.splitlines():
        if line.startswith("Password: "):
            return line.removeprefix("Password: ")
    raise AssertionError(f"no password in output: {output!r}")


def test_create_makes_a_user_with_a_printed_password(
    db: Session, capsys: pytest.CaptureFixture[str]
) -> None:
    assert run(["create", "Anna"], db) == 0

    user = db.scalar(select(User).where(User.username == "anna"))
    assert user is not None
    assert user.is_admin is False
    password = printed_password(capsys.readouterr().out)
    assert verify_password(password, user.password_hash)


def test_create_admin(db: Session) -> None:
    assert run(["create", "kristof", "--admin"], db) == 0
    user = db.scalar(select(User).where(User.username == "kristof"))
    assert user is not None
    assert user.is_admin is True


def test_create_refuses_an_existing_username(
    db: Session, capsys: pytest.CaptureFixture[str]
) -> None:
    run(["create", "anna"], db)
    assert run(["create", "ANNA"], db) == 1
    assert "already exists" in capsys.readouterr().err


def test_set_password_replaces_the_password(
    db: Session, capsys: pytest.CaptureFixture[str]
) -> None:
    run(["create", "anna"], db)
    old = printed_password(capsys.readouterr().out)

    assert run(["set-password", "anna"], db) == 0

    new = printed_password(capsys.readouterr().out)
    user = db.scalar(select(User).where(User.username == "anna"))
    assert user is not None
    assert verify_password(new, user.password_hash)
    assert not verify_password(old, user.password_hash)


def test_set_password_for_an_unknown_user(db: Session) -> None:
    assert run(["set-password", "nobody"], db) == 1


def test_list_shows_users(db: Session, capsys: pytest.CaptureFixture[str]) -> None:
    run(["create", "anna"], db)
    run(["create", "kristof", "--admin"], db)
    capsys.readouterr()

    assert run(["list"], db) == 0

    output = capsys.readouterr().out
    assert "anna" in output
    assert "kristof" in output
    assert "admin" in output
