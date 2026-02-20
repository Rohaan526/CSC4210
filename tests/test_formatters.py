# Developer: Rohaan Mohamed

from rohaan_processor.core import convert


def test_bin_output_is_32_bits() -> None:
    result = convert(-12, "BIN")
    assert result.value_out == "11111111111111111111111111110100"
    assert len(result.value_out) == 32


def test_hex_output_uses_prefix_and_uppercase_8_digits() -> None:
    result = convert(-12, "HEX")
    assert result.value_out == "0xFFFFFFF4"


def test_hex_for_positive_value() -> None:
    result = convert(123, "HEX")
    assert result.value_out == "0x0000007B"
