from sqlalchemy import (
    Column,
    BigInteger,
    Integer,
    String,
    DateTime,
    func
)

from sqlalchemy import Numeric
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)

    telegram_id = Column(
        BigInteger,
        unique=True,
        nullable=False
    )

    username = Column(String(255))
    first_name = Column(String(255))

    created_at = Column(
        DateTime,
        server_default=func.now()
    )


class Transaction(Base):

    __tablename__ = "transactions"



    id = Column(Integer, primary_key=True)



    user_id = Column(

        Integer,

        nullable=False

    )



    amount = Column(

        Numeric(10, 2),

        nullable=False

    )



    category = Column(

        String(100)

    )



    description = Column(

        String(255)

    )



    created_at = Column(

        DateTime,

        server_default=func.now()

    )