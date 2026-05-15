from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP


def calculate_sales_bonus(
    *,
    closed_deals: int,
    total_revenue: Decimal,
    overdue_tasks: int,
    customer_retention_rate: float,
) -> Decimal:
    if closed_deals < 0 or total_revenue < 0 or overdue_tasks < 0:
        raise ValueError("Bonus inputs must be non-negative.")
    if not 0 <= customer_retention_rate <= 1:
        raise ValueError("Customer retention rate must be between 0 and 1.")

    base_bonus = Decimal("300")
    deal_bonus = Decimal(closed_deals) * Decimal("120")
    revenue_bonus = total_revenue * Decimal("0.015")
    retention_bonus = Decimal(str(customer_retention_rate)) * Decimal("500")
    task_penalty = Decimal(overdue_tasks) * Decimal("45")

    total_bonus = base_bonus + deal_bonus + revenue_bonus + retention_bonus - task_penalty
    return max(total_bonus, Decimal("0")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

