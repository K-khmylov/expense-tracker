from database.db import SessionLocal
from database.models import Transaction


def create_transaction(
    user_id: int,
    amount: float,
    description: str,
    category: str = "Другое"
):
    db = SessionLocal()

    try:
        transaction = Transaction(
            user_id=user_id,
            amount=amount,
            description=description,
            category=category
        )

        db.add(transaction)
        db.commit()

        return transaction

    finally:
        db.close()