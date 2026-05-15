from enum import StrEnum


class ClientStatus(StrEnum):
    LEAD = "lead"
    QUALIFIED = "qualified"
    PROPOSAL = "proposal"
    CUSTOMER = "customer"
    CHURN_RISK = "churn_risk"


class LeadSource(StrEnum):
    WEBSITE = "website"
    REFERRAL = "referral"
    PARTNER = "partner"
    COLD_OUTREACH = "cold_outreach"
    AD_CAMPAIGN = "ad_campaign"


class DealStatus(StrEnum):
    OPEN = "open"
    WON = "won"
    LOST = "lost"


class TaskPriority(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class TaskStatus(StrEnum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    DONE = "done"
    OVERDUE = "overdue"

