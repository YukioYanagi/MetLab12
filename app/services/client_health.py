from __future__ import annotations

from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.enums import ClientStatus, DealStatus, LeadSource, TaskStatus
from app.models import Client, Contact, Deal, Task


def calculate_client_health_score(
    *,
    annual_revenue: Decimal,
    status: ClientStatus,
    lead_source: LeadSource,
    active_deals_amount: Decimal = Decimal("0"),
    overdue_tasks: int = 0,
    primary_contacts: int = 0,
) -> int:
    score = 32
    revenue_value = float(annual_revenue)

    if revenue_value >= 1_000_000:
        score += 20
    elif revenue_value >= 500_000:
        score += 14
    elif revenue_value >= 100_000:
        score += 8
    else:
        score += 3

    status_adjustments = {
        ClientStatus.LEAD: 4,
        ClientStatus.QUALIFIED: 10,
        ClientStatus.PROPOSAL: 14,
        ClientStatus.CUSTOMER: 18,
        ClientStatus.CHURN_RISK: -12,
    }
    source_adjustments = {
        LeadSource.WEBSITE: 4,
        LeadSource.REFERRAL: 10,
        LeadSource.PARTNER: 8,
        LeadSource.COLD_OUTREACH: 2,
        LeadSource.AD_CAMPAIGN: 5,
    }

    score += status_adjustments[status]
    score += source_adjustments[lead_source]
    score += min(int(active_deals_amount / Decimal("10000")), 18)
    score += min(primary_contacts * 3, 9)
    score -= min(overdue_tasks * 6, 24)

    return max(0, min(score, 100))


def refresh_client_health_score(db: Session, client: Client) -> int:
    if client.id is None:
        client.health_score = calculate_client_health_score(
            annual_revenue=client.annual_revenue,
            status=client.status,
            lead_source=client.lead_source,
        )
        return client.health_score

    active_deals_amount = db.scalar(
        select(func.coalesce(func.sum(Deal.amount), 0)).where(
            Deal.client_id == client.id,
            Deal.status == DealStatus.OPEN,
        )
    )
    overdue_tasks = db.scalar(
        select(func.count(Task.id)).where(
            Task.client_id == client.id,
            Task.status == TaskStatus.OVERDUE,
        )
    )
    primary_contacts = db.scalar(
        select(func.count(Contact.id)).where(
            Contact.client_id == client.id,
            Contact.is_primary.is_(True),
        )
    )

    client.health_score = calculate_client_health_score(
        annual_revenue=client.annual_revenue,
        status=client.status,
        lead_source=client.lead_source,
        active_deals_amount=Decimal(str(active_deals_amount or 0)),
        overdue_tasks=int(overdue_tasks or 0),
        primary_contacts=int(primary_contacts or 0),
    )
    return client.health_score

