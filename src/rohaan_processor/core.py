# Developer: Rohaan Mohamed
"""Core 32-bit overflow, saturation, and conversion pipeline."""

from .constants import BIN_WIDTH, MAX_INT32, MIN_INT32, UINT32_MASK
from .formatters import format_bin, format_dec_from_bin32, format_hex_from_bin32
from .models import ConversionResult


def detect_overflow(value: int) -> int:
    """Return 1 if value is outside signed 32-bit range, else 0."""
    return int(value < MIN_INT32 or value > MAX_INT32)


def saturate_to_int32(value: int) -> tuple[int, int, int]:
    """Clamp to int32 range and return (clamped, overflow, saturated)."""
    overflow = detect_overflow(value)
    if value > MAX_INT32:
        return MAX_INT32, overflow, 1
    if value < MIN_INT32:
        return MIN_INT32, overflow, 1
    return value, overflow, 0


def to_bin32_twos_complement(value: int) -> str:
    """Convert signed integer to exactly 32-bit two's-complement string."""
    return f"{value & UINT32_MASK:0{BIN_WIDTH}b}"


def convert(value: int, selector: str) -> ConversionResult:
    """Run one invocation: range checks, saturation, and output formatting."""
    clamped_value, overflow, saturated = saturate_to_int32(value)

    # Internal representation used for all output paths.
    bin32 = to_bin32_twos_complement(clamped_value)

    if selector == "DEC":
        value_out = format_dec_from_bin32(bin32)
    elif selector == "BIN":
        value_out = format_bin(bin32)
    elif selector == "HEX":
        value_out = format_hex_from_bin32(bin32)
    else:
        raise ValueError("selector must be one of DEC, BIN, HEX")

    return ConversionResult(value_out=value_out, overflow=overflow, saturated=saturated)
