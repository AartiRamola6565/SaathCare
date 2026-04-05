"""initial migration

Revision ID: 0001
Revises: 
Create Date: 2026-01-01 00:00:00.000000
"""
from alembic import op
import sqlalchemy as sa

revision = '0001'
down_revision = None
branch_labels = None
def upgrade():
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('username', sa.String(length=128), nullable=False, unique=True),
        sa.Column('email', sa.String(length=320), nullable=False, unique=True),
        sa.Column('hashed_password', sa.String(), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default=sa.sql.expression.true()),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )
    op.create_table(
        'leads',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(length=128), nullable=False),
        sa.Column('email', sa.String(length=320), nullable=False),
        sa.Column('phone', sa.String(length=24), nullable=False),
        sa.Column('user_city', sa.String(length=128), nullable=False),
        sa.Column('parent_city', sa.String(length=128), nullable=False),
        sa.Column('parent_age_range', sa.String(length=24), nullable=False),
        sa.Column('concern', sa.String(length=256), nullable=False),
        sa.Column('interest_type', sa.String(length=64), nullable=False),
        sa.Column('willing_to_pay', sa.Boolean(), nullable=False, server_default=sa.text('false')),
        sa.Column('utm_source', sa.String(length=128), nullable=True),
        sa.Column('status', sa.String(length=32), nullable=False, server_default=sa.text("'new'")),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )
    op.create_table(
        'consultations',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(length=128), nullable=False),
        sa.Column('email', sa.String(length=320), nullable=False),
        sa.Column('phone', sa.String(length=24), nullable=False),
        sa.Column('preferred_time', sa.String(length=128), nullable=False),
        sa.Column('parent_city', sa.String(length=128), nullable=False),
        sa.Column('note', sa.String(length=1024), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )
    op.create_table(
        'contact_messages',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(length=128), nullable=False),
        sa.Column('email', sa.String(length=320), nullable=False),
        sa.Column('message', sa.String(length=1024), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )
    op.create_table(
        'lead_notes',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('lead_id', sa.Integer(), nullable=False),
        sa.Column('note', sa.String(length=1024), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )

def downgrade():
    op.drop_table('lead_notes')
    op.drop_table('contact_messages')
    op.drop_table('consultations')
    op.drop_table('leads')
    op.drop_table('users')
