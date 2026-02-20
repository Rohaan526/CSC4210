# Developer: Rohaan Mohamed

from rohaan_processor.constants import MAX_INT32, MIN_INT32
from rohaan_processor.core import convert


def test_no_overflow_in_range() -> None:
    result = convert(123, "DEC")
    assert result.value_out == "123"
    assert result.overflow == 0
    assert result.saturated == 0


def test_zero_case() -> None:
    result = convert(0, "DEC")
    assert result.value_out == "0"
    assert result.overflow == 0
    assert result.saturated == 0


def test_negative_case() -> None:
    result = convert(-123, "DEC")
    assert result.value_out == "-123"
    assert result.overflow == 0
    assert result.saturated == 0


def test_boundary_values() -> None:
    max_result = convert(MAX_INT32, "DEC")
    min_result = convert(MIN_INT32, "DEC")
    assert max_result.value_out == str(MAX_INT32)
    assert min_result.value_out == str(MIN_INT32)
    assert max_result.overflow == 0 and max_result.saturated == 0
    assert min_result.overflow == 0 and min_result.saturated == 0


def test_positive_overflow_saturates_to_max() -> None:
    result = convert(MAX_INT32 + 1, "DEC")
    assert result.value_out == str(MAX_INT32)
    assert result.overflow == 1
    assert result.saturated == 1


def test_negative_overflow_saturates_to_min() -> None:
    result = convert(MIN_INT32 - 1, "DEC")
    assert result.value_out == str(MIN_INT32)
    assert result.overflow == 1
    assert result.saturated == 1
