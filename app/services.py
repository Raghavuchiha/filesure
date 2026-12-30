import re

from app.data.company_types import COMPANY_TYPES
from app.data.states import STATES
from app.models import (
    IdentifierDetails,
    ValidationResponse,
    ValidationResult,
)
from app.validators.cin_validator import validate_cin
from app.validators.llpin_validator import validate_llpin
from app.company_lookup import get_company_details


def normalize_identifiers(identifiers: list[str]) -> list[dict[str, str]]:
    """Trim and uppercase inputs, ignoring blank lines but preserving duplicates."""
    normalized_inputs = []
    for identifier in identifiers:
        normalized = identifier.strip().upper()
        if normalized:
            normalized_inputs.append({
                "original_input": identifier,
                "normalized_input": normalized,
            })
    return normalized_inputs


def detect_identifier(identifier: str) -> str:
    """Classify likely CIN and LLPIN inputs before field-level validation."""
    if len(identifier) == 21:
        return "CIN"
    if re.fullmatch(r"[A-Z]{3}-\d{4}", identifier):
        return "LLPIN"
    return "UNKNOWN"


def process_batch(identifiers: list[str]) -> ValidationResponse:
    normalized_inputs = normalize_identifiers(identifiers)
    results = []

    for item in normalized_inputs:
        original = item["original_input"]
        normalized = item["normalized_input"]
        identifier_type = detect_identifier(normalized)

        if identifier_type == "CIN":
            validation = validate_cin(normalized, STATES, COMPANY_TYPES)
        elif identifier_type == "LLPIN":
            validation = validate_llpin(normalized)
        else:
            validation = {
                "is_valid": False,
                "details": None,
                "errors": ["Unsupported identifier format."],
            }

        details = validation["details"]
        company_data = None
        lookup_status = "not_attempted"

        # Registry lookup is enrichment only. It never determines format validity.
        if identifier_type == "CIN" and validation["is_valid"]:
            try:
                company_data = get_company_details(normalized)
                lookup_status = "found" if company_data else "not_found"
            except Exception:
                # Keep primary validation available if the external lookup fails.
                lookup_status = "unavailable"

        results.append(
            ValidationResult(
                original_input=original,
                normalized_input=normalized,
                identifier_type=identifier_type,
                is_valid=validation["is_valid"],
                details=IdentifierDetails(**details) if details else None,
                company_data=company_data,
                company_lookup_status=lookup_status,
                errors=validation["errors"],
            )
        )

    valid_count = sum(result.is_valid for result in results)
    return ValidationResponse(
        total=len(results),
        valid=valid_count,
        invalid=len(results) - valid_count,
        results=results,
    )
