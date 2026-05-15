"""Create CRM sales schema."""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "20260515_01"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "clients",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("code", sa.String(length=14), nullable=False),
        sa.Column("company_name", sa.String(length=120), nullable=False),
        sa.Column("contact_email", sa.String(length=255), nullable=False),
        sa.Column("phone", sa.String(length=20), nullable=False),
        sa.Column("industry", sa.String(length=60), nullable=False),
        sa.Column("status", sa.Enum("LEAD", "QUALIFIED", "PROPOSAL", "CUSTOMER", "CHURN_RISK", name="clientstatus"), nullable=False),
        sa.Column("annual_revenue", sa.Numeric(12, 2), nullable=False),
        sa.Column("lead_source", sa.Enum("WEBSITE", "REFERRAL", "PARTNER", "COLD_OUTREACH", "AD_CAMPAIGN", name="leadsource"), nullable=False),
        sa.Column("account_manager", sa.String(length=80), nullable=False),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.CheckConstraint("annual_revenue >= 0", name="ck_clients_annual_revenue_non_negative"),
        sa.UniqueConstraint("code", name="uq_clients_code"),
        sa.UniqueConstraint("contact_email", name="uq_clients_contact_email"),
    )
    op.create_index("ix_clients_id", "clients", ["id"])

    op.create_table(
        "pipeline_stages",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(length=60), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.Column("probability_percent", sa.Integer(), nullable=False),
        sa.Column("is_closed", sa.Boolean(), server_default=sa.text("0"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.CheckConstraint("probability_percent >= 0 AND probability_percent <= 100", name="ck_pipeline_probability_range"),
        sa.UniqueConstraint("name", name="uq_pipeline_stage_name"),
        sa.UniqueConstraint("position", name="uq_pipeline_stage_position"),
    )

    op.create_table(
        "contacts",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("client_id", sa.Integer(), nullable=False),
        sa.Column("full_name", sa.String(length=120), nullable=False),
        sa.Column("role", sa.String(length=80), nullable=False),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.Column("phone", sa.String(length=20), nullable=False),
        sa.Column("is_primary", sa.Boolean(), server_default=sa.text("0"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.ForeignKeyConstraint(["client_id"], ["clients.id"], ondelete="CASCADE"),
    )
    op.create_index("ix_contacts_client_id", "contacts", ["client_id"])

    op.create_table(
        "deals",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("client_id", sa.Integer(), nullable=False),
        sa.Column("stage_id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(length=140), nullable=False),
        sa.Column("amount", sa.Numeric(12, 2), nullable=False),
        sa.Column("status", sa.Enum("OPEN", "WON", "LOST", name="dealstatus"), nullable=False),
        sa.Column("expected_close_date", sa.Date(), nullable=False),
        sa.Column("owner_name", sa.String(length=80), nullable=False),
        sa.Column("win_probability", sa.Integer(), server_default=sa.text("0"), nullable=False),
        sa.Column("lost_reason", sa.String(length=255), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.CheckConstraint("amount >= 0", name="ck_deals_amount_non_negative"),
        sa.CheckConstraint("win_probability >= 0 AND win_probability <= 100", name="ck_deals_probability_range"),
        sa.ForeignKeyConstraint(["client_id"], ["clients.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["stage_id"], ["pipeline_stages.id"], ondelete="RESTRICT"),
    )
    op.create_index("ix_deals_client_id", "deals", ["client_id"])
    op.create_index("ix_deals_stage_id", "deals", ["stage_id"])

    op.create_table(
        "tasks",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("client_id", sa.Integer(), nullable=False),
        sa.Column("deal_id", sa.Integer(), nullable=True),
        sa.Column("title", sa.String(length=140), nullable=False),
        sa.Column("due_date", sa.Date(), nullable=False),
        sa.Column("priority", sa.Enum("LOW", "MEDIUM", "HIGH", name="taskpriority"), nullable=False),
        sa.Column("status", sa.Enum("OPEN", "IN_PROGRESS", "DONE", "OVERDUE", name="taskstatus"), nullable=False),
        sa.Column("assigned_to", sa.String(length=80), nullable=False),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.ForeignKeyConstraint(["client_id"], ["clients.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["deal_id"], ["deals.id"], ondelete="SET NULL"),
    )
    op.create_index("ix_tasks_client_id", "tasks", ["client_id"])
    op.create_index("ix_tasks_deal_id", "tasks", ["deal_id"])

    op.bulk_insert(
        sa.table(
            "pipeline_stages",
            sa.column("name", sa.String()),
            sa.column("position", sa.Integer()),
            sa.column("probability_percent", sa.Integer()),
            sa.column("is_closed", sa.Boolean()),
        ),
        [
            {"name": "Lead", "position": 1, "probability_percent": 10, "is_closed": False},
            {"name": "Qualification", "position": 2, "probability_percent": 30, "is_closed": False},
            {"name": "Proposal", "position": 3, "probability_percent": 60, "is_closed": False},
            {"name": "Negotiation", "position": 4, "probability_percent": 80, "is_closed": False},
            {"name": "Won", "position": 5, "probability_percent": 100, "is_closed": True},
        ],
    )


def downgrade() -> None:
    op.drop_index("ix_tasks_deal_id", table_name="tasks")
    op.drop_index("ix_tasks_client_id", table_name="tasks")
    op.drop_table("tasks")
    op.drop_index("ix_deals_stage_id", table_name="deals")
    op.drop_index("ix_deals_client_id", table_name="deals")
    op.drop_table("deals")
    op.drop_index("ix_contacts_client_id", table_name="contacts")
    op.drop_table("contacts")
    op.drop_table("pipeline_stages")
    op.drop_index("ix_clients_id", table_name="clients")
    op.drop_table("clients")

    sa.Enum(name="taskstatus").drop(op.get_bind(), checkfirst=False)
    sa.Enum(name="taskpriority").drop(op.get_bind(), checkfirst=False)
    sa.Enum(name="dealstatus").drop(op.get_bind(), checkfirst=False)
    sa.Enum(name="leadsource").drop(op.get_bind(), checkfirst=False)
    sa.Enum(name="clientstatus").drop(op.get_bind(), checkfirst=False)

