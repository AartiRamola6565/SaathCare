from __future__ import annotations

from typing import Optional, Literal
from pydantic import BaseModel, EmailStr, constr, validator


class WaitlistSubmission(BaseModel):
    name: constr(strip_whitespace=True, min_length=2, max_length=128)
    email: EmailStr
    phone: constr(strip_whitespace=True, min_length=10, max_length=24)
    user_city: constr(strip_whitespace=True, min_length=2, max_length=128)
    parent_city: constr(strip_whitespace=True, min_length=2, max_length=128)
    parent_age_range: constr(strip_whitespace=True, min_length=1, max_length=24)
    concern: constr(strip_whitespace=True, min_length=8, max_length=256)
    interest_type: Literal['early access', 'pilot', 'consultation']
    willing_to_pay: bool
    utm_source: Optional[str] = None
    honeypot: Optional[str] = None

    @validator('honeypot')
    def no_spam(cls, value):
        if value:
            raise ValueError('spam detected')
        return value


class ConsultationSubmission(BaseModel):
    name: constr(strip_whitespace=True, min_length=2, max_length=128)
    email: EmailStr
    phone: constr(strip_whitespace=True, min_length=10, max_length=24)
    preferred_time: constr(strip_whitespace=True, min_length=4, max_length=128)
    parent_city: constr(strip_whitespace=True, min_length=2, max_length=128)
    note: Optional[constr(strip_whitespace=True, max_length=1024)] = None
    utm_source: Optional[str] = None
    honeypot: Optional[str] = None

    @validator('honeypot')
    def no_spam(cls, value):
        if value:
            raise ValueError('spam detected')
        return value


class ContactForm(BaseModel):
    name: constr(strip_whitespace=True, min_length=2, max_length=128)
    email: EmailStr
    message: constr(strip_whitespace=True, min_length=12, max_length=1024)
    honeypot: Optional[str] = None

    @validator('honeypot')
    def no_spam(cls, value):
        if value:
            raise ValueError('spam detected')
        return value


class LoginForm(BaseModel):
    username: str
    password: str


class LeadStatusUpdate(BaseModel):
    status: Literal['new', 'contacted', 'qualified', 'pilot-ready', 'not now']
    note: Optional[constr(strip_whitespace=True, max_length=1024)] = None
