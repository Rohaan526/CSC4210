# Developer: Rohaan Mohamed
"""Output formatting for DEC/BIN/HEX views of a 32-bit value."""

from .constants import BIN_WIDTH, HEX_WIDTH


def format_dec_from_bin32(bin32: str) -> str:
    """Render signed decimal from a two's-complement 32-bit bitstring."""
    unsigned_value = int(bin32, 2)
    if unsigned_value & (1 << (BIN_WIDTH - 1)):
        return str(unsigned_value - (1 << BIN_WIDTH))
    return str(unsigned_value)


def format_bin(bin32: str) -> str:
    """Return the 32-bit binary string unchanged."""
    return bin32


def format_hex_from_bin32(bin32: str) -> str:
    """Render uppercase 8-digit hex with 0x prefix."""
    return f"0x{int(bin32, 2):0{HEX_WIDTH}X}"
