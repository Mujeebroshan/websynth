"""provider_health_table

Revision ID: 010_provider_health
Revises: 009_api_usage_logs
Create Date: 2026-06-24 12:09:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = '010_provider_health'
down_revision: Union[str, None] = '009_api_usage_logs'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.create_table(
        'provider_health',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('provider', sa.String(), nullable=False),
        sa.Column('is_healthy', sa.Boolean(), nullable=True),
        sa.Column('last_check', sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_provider_health_provider'), 'provider_health', ['provider'], unique=True)

def downgrade() -> None:
    op.drop_index(op.f('ix_provider_health_provider'), table_name='provider_health')
    op.drop_table('provider_health')
