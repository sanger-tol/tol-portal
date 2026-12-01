"""add web_app columns

Revision ID: 614b0dc0d04e
Revises: 4893299ca751
Create Date: 2026-11-30 15:53:28.587026

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '614b0dc0d04e'
down_revision = '4893299ca751'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        'data_source_instance',
        sa.Column(
            'description',
            sa.String(),
            nullable=False,
            server_default=sa.text("''")
        )
    )
    op.add_column(
        'web_app',
        sa.Column(
            'description',
            sa.String(),
            nullable=False,
            server_default=sa.text("''")
        )
    )
    op.add_column(
        'web_app',
        sa.Column(
            'default_roles',
            sa.JSON(),
            nullable=False,
            server_default=sa.text("'{}'")
        )
    )

def downgrade() -> None:
    op.drop_column('data_source_instance', 'description')
    op.drop_column('web_app', 'description')
    op.drop_column('web_app', 'default_roles')