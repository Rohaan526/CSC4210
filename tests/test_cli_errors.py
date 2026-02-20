# Developer: Rohaan Mohamed

import pytest

from rohaan_processor.cli import main


def test_cli_requires_exactly_two_args() -> None:
    with pytest.raises(SystemExit):
        main([])


def test_cli_rejects_invalid_decimal_input() -> None:
    with pytest.raises(ValueError):
        main(["12.5", "DEC"])


def test_cli_rejects_invalid_selector() -> None:
    with pytest.raises(ValueError):
        main(["12", "OCT"])
