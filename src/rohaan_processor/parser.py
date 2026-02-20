# Developer: Rohaan Mohamed
"""Input parsing and validation utilities."""

import re

from .constants import VALID_SELECTORS

_DECIMAL_PATTERN = re.compile(r"^[+-]?\d+$")


def parse_signed_decimal(raw_value: str) -> int:
    """Parse one signed decimal integer token."""
    if raw_value is None or not _DECIMAL_PATTERN.fullmatch(raw_value):
        raise ValueError("input must be a signed decimal integer")
    return int(raw_value, 10)


def parse_selector(raw_selector: str) -> str:
    """Parse output selector token from {DEC, BIN, HEX}."""
    if raw_selector is None:
        raise ValueError("selector must be one of DEC, BIN, HEX")
    selector = raw_selector.upper()
    if selector not in VALID_SELECTORS:
        raise ValueError("selector must be one of DEC, BIN, HEX")
    return selector
