"""store request-audit conversation identifiers

Revision ID: c4f7a9d2e615
Revises: b2d9e4a7c813
Create Date: 2026-12-04 00:00:00.000000
"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

revision: str = "c4f7a9d2e615"
down_revision: str | Sequence[str] | None = "b2d9e4a7c813"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    with op.batch_alter_table("request_audit_records") as batch_op:
        batch_op.add_column(
            sa.Column(
                "conversation_id",
                sa.String(length=128),
                nullable=False,
                server_default="",
            )
        )


def downgrade() -> None:
    # Plain DROP COLUMN: a batch table rebuild would cascade-delete the
    # verification rows that reference request_audit_records.
    op.drop_column("request_audit_records", "conversation_id")
