from app.validators.cin_validator import validate_cin
from app.data.states import STATES
from app.data.company_types import COMPANY_TYPES


def test_valid_cin():
    result = validate_cin("L17110MH1973PLC019786", STATES, COMPANY_TYPES)
    assert result["is_valid"] is True
    assert result["details"]["state"] == "Maharashtra"
    assert result["details"]["incorporation_year"] == 1973


def test_invalid_cin_length():
    result = validate_cin("SHORT", STATES, COMPANY_TYPES)
    assert result["is_valid"] is False
    assert "21 characters" in result["errors"][0]


def test_collects_multiple_cin_errors():
    result = validate_cin("X12A00ZZ2099XYZABC123", STATES, COMPANY_TYPES)
    assert result["is_valid"] is False
    assert len(result["errors"]) >= 2
