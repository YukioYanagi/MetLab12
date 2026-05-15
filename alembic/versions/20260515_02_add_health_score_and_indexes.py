"""Add client health score and search indexes."""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "20260515_02"
down_revision = "20260515_01"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "clients",
        sa.Column("health_score", sa.Integer(), nullable=False, server_default="0"),
    )
    op.create_index("ix_clients_company_name", "clients", ["company_name"])
    op.create_index("ix_clients_status", "clients", ["status"])
    op.create_index("ix_clients_code", "clients", ["code"], unique=True)
    op.create_index("ix_deals_status", "deals", ["status"])
    op.create_index("ix_deals_expected_close_date", "deals", ["expected_close_date"])
    op.create_index("ix_tasks_status", "tasks", ["status"])
    op.create_index("ix_tasks_due_date", "tasks", ["due_date"])

    op.execute(
        """
        UPDATE clients
        SET health_score = CASE status
            WHEN 'CUSTOMER' THEN 75
            WHEN 'PROPOSAL' THEN 62
            WHEN 'QUALIFIED' THEN 55
            WHEN 'LEAD' THEN 40
            ELSE 25
        END
        """
    )


def downgrade() -> None:
    op.drop_index("ix_tasks_due_date", table_name="tasks")
    op.drop_index("ix_tasks_status", table_name="tasks")
    op.drop_index("ix_deals_expected_close_date", table_name="deals")
    op.drop_index("ix_deals_status", table_name="deals")
    op.drop_index("ix_clients_code", table_name="clients")
    op.drop_index("ix_clients_status", table_name="clients")
    op.drop_index("ix_clients_company_name", table_name="clients")
    op.drop_column("clients", "health_score")

