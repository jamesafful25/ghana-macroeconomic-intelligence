
"""add data source foreign key to economic observations

Revision ID: aaab069bd44f
Revises: c439ccbf2425
Create Date: 2026-11-26 12:58:09.076001

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'aaab069bd44f'
down_revision: Union[str, Sequence[str], None] = 'c439ccbf2425'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.add_column(
        'economic_observations',
        sa.Column('source_id', sa.Integer(), nullable=False)
    )

    op.create_foreign_key(
        'fk_economic_observations_source_id_economic_data_sources',
        'economic_observations',
        'economic_data_sources',
        ['source_id'],
        ['id']
    )


def downgrade() -> None:
    """Downgrade schema."""

    op.drop_constraint(
        'fk_economic_observations_source_id_economic_data_sources',
        'economic_observations',
        type_='foreignkey'
    )

    op.drop_column('economic_observations', 'source_id')
