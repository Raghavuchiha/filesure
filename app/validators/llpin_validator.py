import re


def validate_llpin(llpin: str) -> dict:
    errors = []

    if len(llpin) != 8:
        errors.append("LLPIN must contain exactly 8 characters.")
    elif not re.fullmatch(r"[A-Z]{3}-\d{4}", llpin):
        errors.append(
            "Invalid LLPIN format. Expected 3 letters, a hyphen, "
            "and 4 digits (e.g. AAA-1234)."
        )

    if errors:
        return {"is_valid": False, "details": None, "errors": errors}

    return {
        "is_valid": True,
        "details": {"entity_type": "Limited Liability Partnership"},
        "errors": [],
    }
