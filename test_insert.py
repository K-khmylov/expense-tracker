from database.db import SessionLocal
from database.models import Transaction

db = SessionLocal()

t = Transaction(
    user_id=1,
    amount=10,
    description="лидл",
    category="Продукты"
)

db.add(t)
db.commit()

print("OK")