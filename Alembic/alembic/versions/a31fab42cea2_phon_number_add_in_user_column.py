"""Phon number add in user column

Revision ID: a31fab42cea2
Revises: 
Create Date: 2026-12-15 09:30:48.394129

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a31fab42cea2'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('users', sa.Column('phon_number', sa.String(20), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    pass
