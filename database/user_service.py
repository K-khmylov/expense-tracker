from database.db import SessionLocal
from database.models import User


def get_or_create_user(
    telegram_id: int,
    username: str | None,
    first_name: str | None
):
    db = SessionLocal()

    try:
        user = (
            db.query(User)
            .filter(
                User.telegram_id == telegram_id
            )
            .first()
        )

        if user:
            return user

        user = User(
            telegram_id=telegram_id,
            username=username,
            first_name=first_name
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        return user

    finally:
        db.close()

def get_user_by_telegram_id(
    telegram_id: int
):
    db = SessionLocal()

    try:
        return (
            db.query(User)
            .filter(
                User.telegram_id == telegram_id
            )
            .first()
        )

    finally:
        db.close()