"""Manage users from the command line. There is no sign-up page: an admin creates every user.

    make user u=anna          # create a user; prints a new password once
    make admin u=kristof      # create an admin
    make password u=anna      # give a user a new password (signs them out everywhere)
    make users                # list the users

Or directly, from backend/: `uv run python -m app.users create anna [--admin] [--prompt]`.
`--prompt` asks for the password instead of generating one.
"""

import argparse
import getpass
import secrets
import sys

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.auth import create_user, find_user, hash_password
from app.db import engine
from app.models import LoginSession, User

# No look-alikes (0/o, 1/l/i), so a password read aloud or from a screen is typed right
_ALPHABET = "abcdefghjkmnpqrstuvwxyz23456789"


def generate_password() -> str:
    """A readable random password such as `k7mq-x3vt-p9wd-h4ne` (about 80 bits)."""
    groups = ("".join(secrets.choice(_ALPHABET) for _ in range(4)) for _ in range(4))
    return "-".join(groups)


def _new_password(prompt: bool) -> str:
    if not prompt:
        return generate_password()
    password = getpass.getpass("New password: ")
    if len(password) < 8 or password != getpass.getpass("Again: "):
        raise SystemExit("Passwords must match and be at least 8 characters.")
    return password


def _print_password(password: str, prompted: bool) -> None:
    if not prompted:
        print(f"Password: {password}")
        print("It is shown only this once — pass it on now.")


def create(db: Session, username: str, admin: bool, prompt: bool) -> int:
    if find_user(db, username) is not None:
        print(f"A user named {username!r} already exists.", file=sys.stderr)
        return 1
    password = _new_password(prompt)
    user = create_user(db, username, password, is_admin=admin)
    print(f"Created {'admin' if admin else 'user'} {user.username!r}.")
    _print_password(password, prompt)
    return 0


def set_password(db: Session, username: str, prompt: bool) -> int:
    user = find_user(db, username)
    if user is None:
        print(f"No user named {username!r}.", file=sys.stderr)
        return 1
    password = _new_password(prompt)
    user.password_hash = hash_password(password)
    # Sign them out everywhere: an old session must not outlive the old password
    db.execute(delete(LoginSession).where(LoginSession.user_id == user.id))
    db.commit()
    print(f"New password for {user.username!r}.")
    _print_password(password, prompt)
    return 0


def list_users(db: Session) -> int:
    for user in db.scalars(select(User).order_by(User.username)):
        role = "admin" if user.is_admin else "user"
        print(f"{user.username:<24} {role:<6} created {user.created_at:%Y-%m-%d}")
    return 0


def run(argv: list[str], db: Session) -> int:
    parser = argparse.ArgumentParser(prog="python -m app.users", description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    create_cmd = commands.add_parser("create", help="create a user")
    create_cmd.add_argument("username")
    create_cmd.add_argument("--admin", action="store_true", help="make the user an admin")
    create_cmd.add_argument("--prompt", action="store_true", help="type the password yourself")
    password_cmd = commands.add_parser("set-password", help="give a user a new password")
    password_cmd.add_argument("username")
    password_cmd.add_argument("--prompt", action="store_true", help="type the password yourself")
    commands.add_parser("list", help="list the users")

    args = parser.parse_args(argv)
    match args.command:
        case "create":
            return create(db, args.username, args.admin, args.prompt)
        case "set-password":
            return set_password(db, args.username, args.prompt)
        case _:
            return list_users(db)


if __name__ == "__main__":
    with Session(engine) as session:
        sys.exit(run(sys.argv[1:], session))
