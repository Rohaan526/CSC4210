# Developer: Rohaan Mohamed
"""Typed data models for conversion outputs."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ConversionResult:
    value_out: str
    overflow: int
    saturated: int
