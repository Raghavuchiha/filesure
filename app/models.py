from typing import Any, Literal, Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ValidationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    identifiers: list[str] = Field(
        min_length=1,
        max_length=500,
        description="List of CINs and LLPINs to validate",
    )

    @field_validator("identifiers")
    @classmethod
    def check_identifiers(cls, values: list[str]) -> list[str]:
        if not any(value.strip() for value in values):
            raise ValueError("At least one identifier is required.")
        return values


class IdentifierDetails(BaseModel):
    entity_type: Optional[str] = None
    registration_number: Optional[str] = None
    listing_status: Optional[str] = None
    industry_code: Optional[str] = None
    state: Optional[str] = None
    incorporation_year: Optional[int] = None
    company_type: Optional[str] = None


class ValidationResult(BaseModel):
    original_input: str
    normalized_input: str
    identifier_type: Literal["CIN", "LLPIN", "UNKNOWN"]
    is_valid: bool
    details: Optional[IdentifierDetails] = None
    company_data: Optional[dict[str, Any]] = None
    company_lookup_status: Optional[Literal["found", "not_found", "unavailable", "not_attempted"]] = None
    errors: list[str] = Field(default_factory=list)


class ValidationResponse(BaseModel):
    total: int
    valid: int
    invalid: int
    results: list[ValidationResult]
