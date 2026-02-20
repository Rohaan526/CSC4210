# Developer: Rohaan Mohamed
"""CLI entrypoint for one-shot decimal conversion."""

import argparse
import sys

from .core import convert
from .parser import parse_selector, parse_signed_decimal


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rohaan_processor",
        description="Convert one signed decimal integer using 32-bit signed saturation semantics.",
    )
    parser.add_argument("value", help="signed decimal integer")
    parser.add_argument("selector", help="output selector: DEC|BIN|HEX")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    value = parse_signed_decimal(args.value)
    selector = parse_selector(args.selector)
    result = convert(value, selector)

    print(
        f"value_out={result.value_out} overflow={result.overflow} "
        f"saturated={result.saturated}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
