from sqlmodel import SQLModel
from app.models.models import User, Lead, Consultation, ContactMessage, LeadNote


def create_db_and_tables(engine):
    SQLModel.metadata.create_all(engine)
