from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import event

DATABASE_URL = (
    "postgresql+psycopg2://postgres@localhost:5432/expense_tracker"
)

engine = create_engine(
    DATABASE_URL,
    echo=True
)

@event.listens_for(engine, "connect")
def set_encoding(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("SET client_encoding TO 'UTF8'")
    cursor.close()

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)