"""create post table

Revision ID: 63f494317c74
Revises: 
Create Date: 2026-12-18 18:30:18.894724

"""
from typing import Sequence, Union


# revision identifiers, used by Alembic.
revision: str = '63f494317c74'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
