# Developer: Rohaan Mohamed

from rohaan_processor.cli import main


def test_cli_prints_contract_line_for_valid_input(capsys) -> None:
    rc = main(["-12", "HEX"])
    captured = capsys.readouterr()
    assert rc == 0
    assert captured.out.strip() == "value_out=0xFFFFFFF4 overflow=0 saturated=0"
