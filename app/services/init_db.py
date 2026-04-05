import time
from sqlalchemy.exc import OperationalError
from app.database.session import engine
from app.database.base import create_db_and_tables
from app.services.auth import create_admin_user
from app.core.config import settings


def init_db():
    retries = 8
    while retries:
        try:
            create_db_and_tables(engine)
            create_admin_user(
                username=settings.admin_username,
                email=settings.admin_email,
                password=settings.admin_password,
            )
            return
        except OperationalError:
            retries -= 1
            time.sleep(2)
    raise RuntimeError('Unable to connect to the database after several retries.')
