"""011_add_missing_columns

Revision ID: 011
Revises:
Create Date: 2026-04-19

Note: Columns already added in previous run, this is a marker only.
"""

from __future__ import annotations

revision = "011"
down_revision = "010"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Columns already exist in DB (slug, sticker_blocks, shape_blocks, remix_parent_id)
    # This migration is a marker only to track that upgrade() ran
    pass


def downgrade() -> None:
    pass
