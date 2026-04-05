from __future__ import annotations

from datetime import datetime
from sqlmodel import SQLModel, Field, Column, DateTime, String, Boolean


class User(SQLModel, table=True):
    __tablename__ = 'users'
    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(sa_column=Column('username', String, unique=True, index=True), max_length=128)
    email: str = Field(sa_column=Column('email', String, unique=True, index=True), max_length=320)
    hashed_password: str
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Lead(SQLModel, table=True):
    __tablename__ = 'leads'
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=128)
    email: str = Field(max_length=320)
    phone: str = Field(max_length=24)
    user_city: str = Field(max_length=128)
    parent_city: str = Field(max_length=128)
    parent_age_range: str = Field(max_length=24)
    concern: str = Field(max_length=256)
    interest_type: str = Field(max_length=64)
    willing_to_pay: bool = Field(default=False)
    utm_source: str | None = Field(default=None, max_length=128)
    status: str = Field(default='new', max_length=32)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Consultation(SQLModel, table=True):
    __tablename__ = 'consultations'
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=128)
    email: str = Field(max_length=320)
    phone: str = Field(max_length=24)
    preferred_time: str = Field(max_length=128)
    parent_city: str = Field(max_length=128)
    note: str | None = Field(default=None, max_length=1024)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class ContactMessage(SQLModel, table=True):
    __tablename__ = 'contact_messages'
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=128)
    email: str = Field(max_length=320)
    message: str = Field(max_length=1024)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class LeadNote(SQLModel, table=True):
    __tablename__ = 'lead_notes'
    id: int | None = Field(default=None, primary_key=True)
    lead_id: int = Field(index=True)
    note: str = Field(max_length=1024)
    created_at: datetime = Field(default_factory=datetime.utcnow)
