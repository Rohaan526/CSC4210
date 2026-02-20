# Developer: Rohaan Mohamed

import pytest

from rohaan_processor.constants import MAX_INT32, MIN_INT32, UINT32_MASK
from rohaan_processor.core import convert
from rohaan_processor.parser import parse_selector


def _clamp_int32(value: int) -> int:
    return min(max(value, MIN_INT32), MAX_INT32)


def _expected_flags(value: int) -> tuple[int, int]:
    overflow = int(value < MIN_INT32 or value > MAX_INT32)
    saturated = overflow
    return overflow, saturated


def _expected_output(value: int, selector: str) -> str:
    clamped = _clamp_int32(value)
    if selector == "DEC":
        return str(clamped)
    if selector == "BIN":
        return f"{clamped & UINT32_MASK:032b}"
    if selector == "HEX":
        return f"0x{clamped & UINT32_MASK:08X}"
    raise AssertionError("unexpected selector in test")


# Includes minimum required set + original spot checks.
VALUES_UNDER_TEST = [
    123,
    0,
    -123,
    1,
    -1,
    42,
    -2048,
    MAX_INT32,
    MIN_INT32,
    MAX_INT32 + 1,
    MIN_INT32 - 1,
]


@pytest.mark.parametrize("selector", ["DEC", "BIN", "HEX"])
@pytest.mark.parametrize("value", VALUES_UNDER_TEST)
def test_conversion_output_and_flags_matrix(value: int, selector: str) -> None:
    result = convert(value, selector)

    expected_overflow, expected_saturated = _expected_flags(value)
    expected_output = _expected_output(value, selector)

    assert result.value_out == expected_output
    assert result.overflow == expected_overflow
    assert result.saturated == expected_saturated


@pytest.mark.parametrize("selector", ["DEC", "BIN", "HEX"])
def test_boundary_values_keep_flags_low(selector: str) -> None:
    max_result = convert(MAX_INT32, selector)
    min_result = convert(MIN_INT32, selector)

    assert max_result.overflow == 0
    assert max_result.saturated == 0
    assert min_result.overflow == 0
    assert min_result.saturated == 0


@pytest.mark.parametrize("bad_selector", ["OCT", "", "decimal", "BINARY", "DE C"])
def test_invalid_selector_rejected_in_parser(bad_selector: str) -> None:
    with pytest.raises(ValueError):
        parse_selector(bad_selector)


@pytest.mark.parametrize("bad_selector", ["OCT", "", "decimal", "BINARY", "DE C"])
def test_invalid_selector_rejected_in_core_convert(bad_selector: str) -> None:
    with pytest.raises(ValueError):
        convert(42, bad_selector)
