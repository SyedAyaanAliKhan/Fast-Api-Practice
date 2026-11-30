"""add content column to posts table

Revision ID: 1e2f721a8be8
Revises: 35a04059de1e
Create Date: 2026-11-28 21:43:18.811277

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1e2f721a8be8'
down_revision: Union[str, Sequence[str], None] = '35a04059de1e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts', 'content')
    pass
