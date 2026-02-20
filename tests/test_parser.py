# Developer: Rohaan Mohamed

import pytest

from rohaan_processor.parser import parse_selector, parse_signed_decimal


def test_parse_signed_decimal_valid_samples() -> None:
    assert parse_signed_decimal("123") == 123
    assert parse_signed_decimal("0") == 0
    assert parse_signed_decimal("-45") == -45


def test_parse_signed_decimal_invalid_samples() -> None:
    for raw in ["", " 1", "1.0", "abc", "+-12"]:
        with pytest.raises(ValueError):
            parse_signed_decimal(raw)


def test_parse_selector_valid_samples() -> None:
    assert parse_selector("DEC") == "DEC"
    assert parse_selector("bin") == "BIN"
    assert parse_selector("Hex") == "HEX"


def test_parse_selector_invalid_sample() -> None:
    with pytest.raises(ValueError):
        parse_selector("OCT")
