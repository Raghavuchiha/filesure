from app.validators.llpin_validator import validate_llpin


def test_valid_format_llpin():
    result = validate_llpin("AAA-1234")
    assert result["is_valid"] is True


def test_invalid_llpin():
    result = validate_llpin("INVALID")
    assert result["is_valid"] is False
