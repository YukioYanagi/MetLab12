from decimal import Decimal

from app.enums import ClientStatus, LeadSource
from app.services.bonus import calculate_sales_bonus
from app.services.client_health import calculate_client_health_score


def test_client_health_score_stays_in_bounds() -> None:
    score = calculate_client_health_score(
        annual_revenue=Decimal("5000000"),
        status=ClientStatus.CUSTOMER,
        lead_source=LeadSource.REFERRAL,
        active_deals_amount=Decimal("999999"),
        overdue_tasks=0,
        primary_contacts=5,
    )

    assert score == 100


def test_client_health_score_penalizes_overdue_tasks() -> None:
    score = calculate_client_health_score(
        annual_revenue=Decimal("50000"),
        status=ClientStatus.CHURN_RISK,
        lead_source=LeadSource.COLD_OUTREACH,
        active_deals_amount=Decimal("0"),
        overdue_tasks=8,
        primary_contacts=0,
    )

    assert score < 20


def test_calculate_sales_bonus_returns_positive_decimal() -> None:
    bonus = calculate_sales_bonus(
        closed_deals=4,
        total_revenue=Decimal("250000"),
        overdue_tasks=1,
        customer_retention_rate=0.92,
    )

    assert bonus == Decimal("4945.00")
