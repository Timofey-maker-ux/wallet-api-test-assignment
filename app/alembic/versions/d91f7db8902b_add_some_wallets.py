"""add some wallets

Revision ID: d91f7db8902b
Revises: 6defff242cb7
Create Date: 2025-08-25 13:27:26.405251

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "d91f7db8902b"
down_revision: Union[str, Sequence[str], None] = "6defff242cb7"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute(
        """
            INSERT INTO wallets (id, balance) VALUES
            ('11111111-1111-1111-1111-111111111111', 1000),
            ('22222222-2222-2222-2222-222222222222', 2000),
            ('33333333-3333-3333-3333-333333333333', 3000);
        """
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.execute(
        """
            DELETE FROM wallets WHERE id IN (
                '11111111-1111-1111-1111-111111111111',
                '22222222-2222-2222-2222-222222222222',
                '33333333-3333-3333-3333-333333333333'
            );
        """
    )
