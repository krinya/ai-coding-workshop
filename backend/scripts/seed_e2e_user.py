"""Create or reset the user the browser tests sign in as. Run by frontend/e2e/global-setup.ts,
which makes up a fresh random password for every run and passes it in E2E_PASSWORD."""

import os

from sqlalchemy import delete
from sqlalchemy.orm import Session

from app.auth import create_user, find_user, hash_password
from app.db import engine
from app.models import LoginSession

USERNAME = "e2e-user"

password = os.environ["E2E_PASSWORD"]
with Session(engine) as db:
    user = find_user(db, USERNAME)
    if user is None:
        create_user(db, USERNAME, password)
    else:
        user.password_hash = hash_password(password)
        db.execute(delete(LoginSession).where(LoginSession.user_id == user.id))
        db.commit()
