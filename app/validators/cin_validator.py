from datetime import date
import re

MIN_INCORPORATION_YEAR = 1857


def validate_cin(cin: str, state_codes: dict, company_types: dict) -> dict:
    errors = []

    if len(cin) != 21:
        return {
            "is_valid": False,
            "details": None,
            "errors": ["CIN must contain exactly 21 characters."],
        }

    listing_status = cin[0]
    industry_code = cin[1:6]
    state_code = cin[6:8]
    year = cin[8:12]
    company_code = cin[12:15]
    registration_number = cin[15:21]

    if listing_status not in ("L", "U"):
        errors.append(f"Invalid listing status: {listing_status}. Expected L or U.")

    if not re.fullmatch(r"\d{5}", industry_code):
        errors.append("Industry code must contain exactly 5 digits.")

    if state_code not in state_codes:
        errors.append(f"Unrecognized state code: {state_code}.")

    incorporation_year = None
    if not re.fullmatch(r"\d{4}", year):
        errors.append("Incorporation year must contain 4 digits.")
    else:
        incorporation_year = int(year)
        if not MIN_INCORPORATION_YEAR <= incorporation_year <= date.today().year:
            errors.append(f"Implausible incorporation year: {year}.")

    if company_code not in company_types:
        errors.append(f"Unrecognized company classification: {company_code}.")

    if not re.fullmatch(r"\d{6}", registration_number):
        errors.append("Registration number must contain exactly 6 digits.")

    if errors:
        return {"is_valid": False, "details": None, "errors": errors}

    return {
        "is_valid": True,
        "details": {
            "listing_status": "Listed" if listing_status == "L" else "Unlisted",
            "industry_code": industry_code,
            "state": state_codes[state_code],
            "incorporation_year": incorporation_year,
            "company_type": company_types[company_code],
            "registration_number": registration_number,
        },
        "errors": [],
    }
