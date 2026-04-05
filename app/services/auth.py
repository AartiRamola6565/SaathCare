from passlib.context import CryptContext
from sqlmodel import Session, select
from app.models.models import User
from app.database.session import engine

pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    return pwd_context.verify(password, hashed_password)


def get_admin_user(username: str) -> User | None:
    with Session(engine) as session:
        statement = select(User).where(User.username == username)
        result = session.exec(statement).first()
    return result


def create_admin_user(username: str, email: str, password: str) -> User:
    with Session(engine) as session:
        user = get_admin_user(username)
        if user:
            return user
        user = User(username=username, email=email, hashed_password=hash_password(password))
        session.add(user)
        session.commit()
        session.refresh(user)
    return user


def authenticate_admin(username: str, password: str) -> bool:
    user = get_admin_user(username)
    if not user:
        return False
    return verify_password(password, user.hashed_password)
