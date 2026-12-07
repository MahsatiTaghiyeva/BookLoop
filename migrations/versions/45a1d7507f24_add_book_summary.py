"""Add an optional synopsis to catalogue books."""

from alembic import op
import sqlalchemy as sa

revision = "45a1d7507f24"
down_revision = "6da6ebd17740"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("books", sa.Column("summary", sa.Text(), nullable=True))


def downgrade():
    op.drop_column("books", "summary")
