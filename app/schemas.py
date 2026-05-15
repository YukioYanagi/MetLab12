from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import Annotated

from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints, field_validator, model_validator

from app.enums import ClientStatus, LeadSource

CLIENT_CODE_PATTERN = r"^CLT-\d{4}-\d{5}$"
PHONE_PATTERN = r"^\+?[0-9()\- ]{10,20}$"


def _plain_text_or_none(value: str | None, field_name: str) -> str | None:
    if value is None:
        return None
    if "<" in value or ">" in value:
        raise ValueError(f"{field_name} must not contain HTML tags.")
    return value


class ClientBase(BaseModel):
    code: Annotated[str, StringConstraints(pattern=CLIENT_CODE_PATTERN, min_length=14, max_length=14)]
    company_name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=2, max_length=120)]
    contact_email: EmailStr
    phone: Annotated[str, StringConstraints(pattern=PHONE_PATTERN, min_length=10, max_length=20)]
    industry: Annotated[str, StringConstraints(strip_whitespace=True, min_length=2, max_length=60)]
    status: ClientStatus
    annual_revenue: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    lead_source: LeadSource
    account_manager: Annotated[str, StringConstraints(strip_whitespace=True, min_length=2, max_length=80)]
    notes: Annotated[str | None, StringConstraints(max_length=500)] = None

    @field_validator("company_name", "industry", "account_manager", "notes")
    @classmethod
    def forbid_html(cls, value: str | None, info) -> str | None:
        return _plain_text_or_none(value, info.field_name)


class ClientCreate(ClientBase):
    pass


class ClientUpdate(BaseModel):
    code: Annotated[str | None, StringConstraints(pattern=CLIENT_CODE_PATTERN, min_length=14, max_length=14)] = None
    company_name: Annotated[str | None, StringConstraints(strip_whitespace=True, min_length=2, max_length=120)] = None
    contact_email: EmailStr | None = None
    phone: Annotated[str | None, StringConstraints(pattern=PHONE_PATTERN, min_length=10, max_length=20)] = None
    industry: Annotated[str | None, StringConstraints(strip_whitespace=True, min_length=2, max_length=60)] = None
    status: ClientStatus | None = None
    annual_revenue: Decimal | None = Field(default=None, ge=0, max_digits=12, decimal_places=2)
    lead_source: LeadSource | None = None
    account_manager: Annotated[str | None, StringConstraints(strip_whitespace=True, min_length=2, max_length=80)] = None
    notes: Annotated[str | None, StringConstraints(max_length=500)] = None

    @field_validator("company_name", "industry", "account_manager", "notes")
    @classmethod
    def forbid_html(cls, value: str | None, info) -> str | None:
        return _plain_text_or_none(value, info.field_name)

    @model_validator(mode="after")
    def ensure_any_field_present(self) -> "ClientUpdate":
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided for update.")
        return self


class ClientRead(ClientBase):
    id: int
    health_score: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
