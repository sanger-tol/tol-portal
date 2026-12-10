"""remove standard tables

Revision ID: 1506517d8eb8
Revises: 614b0dc0d04e
Create Date: 2026-12-09 21:49:06.950420

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '1506517d8eb8'
down_revision = '614b0dc0d04e'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.drop_table('entity_diff')
    op.drop_table('component_zone')
    op.drop_table('zone_view')
    op.drop_table('view_board')
    op.drop_table('component')
    op.drop_table('zone')
    op.drop_table('view')
    op.drop_table('board')
    op.drop_table('loader_instance')
    op.drop_table('loader')
    op.drop_table('data_source_config_attribute')
    op.drop_table('data_source_config_relationship')
    op.drop_table('data_source_config_summary')
    op.drop_table('data_source_instance')
    op.drop_table('data_source_config')
    op.drop_table('web_app')


def downgrade() -> None:
    pass
