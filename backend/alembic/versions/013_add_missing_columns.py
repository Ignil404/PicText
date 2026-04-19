"""add_missing_columns

Revision ID: 013
Revises: 012
Create Date: 2026-04-19 20:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "013"
down_revision: str | None = "012"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # Add slug column to templates
    op.add_column("templates", sa.Column("slug", sa.String(length=100), nullable=True))

    # Add sticker_blocks and shape_blocks to render_history
    op.add_column("render_history", sa.Column("sticker_blocks", JSONB, nullable=True))
    op.add_column("render_history", sa.Column("shape_blocks", JSONB, nullable=True))

    # Add remix_parent_id to render_history (self-referential FK for remix feature)
    op.add_column(
        "render_history",
        sa.Column(
            "remix_parent_id",
            sa.UUID(as_uuid=True),
            sa.ForeignKey("render_history.id", ondelete="SET NULL"),
            nullable=True,
        ),
    )


def downgrade() -> None:
    op.drop_column("render_history", "remix_parent_id")
    op.drop_column("render_history", "shape_blocks")
    op.drop_column("render_history", "sticker_blocks")
    op.drop_column("templates", "slug")
