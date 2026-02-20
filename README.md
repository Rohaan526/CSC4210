# Rohaan Processor - Task 1 (Data Systems)

Python implementation of Task 1 for 32-bit signed conversions with overflow detection and saturation.

## Developer
Rohaan Mohamed

## Project Structure

```text
src/rohaan_processor/
  __init__.py
  __main__.py
  cli.py
  constants.py
  core.py
  formatters.py
  models.py
  parser.py
tests/
  test_cli_errors.py
  test_cli_happy_path.py
  test_formatters.py
  test_overflow_and_saturation.py
  test_parser.py
README.md
pyproject.toml
```

## CLI Usage

Run as module:

```bash
PYTHONPATH=src python -m rohaan_processor "<signed_decimal_integer>" "<DEC|BIN|HEX>"
```

Or after editable install:

```bash
pip install -e .
rohaan-processor "<signed_decimal_integer>" "<DEC|BIN|HEX>"
```

### Examples

```bash
PYTHONPATH=src python -m rohaan_processor "-12" HEX
# value_out=0xFFFFFFF4 overflow=0 saturated=0

PYTHONPATH=src python -m rohaan_processor "2147483648" DEC
# value_out=2147483647 overflow=1 saturated=1

PYTHONPATH=src python -m rohaan_processor "-2147483649" BIN
# value_out=10000000000000000000000000000000 overflow=1 saturated=1
```

## Output Contract

Every valid invocation prints one line:

```text
value_out=<formatted_value> overflow=<0|1> saturated=<0|1>
```

- `overflow=1` when input is outside signed 32-bit range.
- `saturated=1` when clamping to `MIN_INT32`/`MAX_INT32` is applied.

## Run Tests

```bash
pip install -e .[dev]
pytest
```

## FR1-FR8 Traceability Checklist

- [x] FR1 Input parsing (`signed decimal`, `DEC|BIN|HEX`): `src/rohaan_processor/parser.py`, `src/rohaan_processor/cli.py`
- [x] FR2 32-bit signed two's-complement data model: `src/rohaan_processor/constants.py`, `src/rohaan_processor/core.py`
- [x] FR3 Internal conversion to exactly 32-bit representation: `src/rohaan_processor/core.py`
- [x] FR4 Overflow detection (`x < MIN_INT32` or `x > MAX_INT32`): `src/rohaan_processor/core.py`
- [x] FR5 Saturation/clamping policy and `saturated` flag: `src/rohaan_processor/core.py`
- [x] FR6 Output formatting DEC/BIN/HEX (HEX style `0x` + uppercase 8 digits): `src/rohaan_processor/formatters.py`, `src/rohaan_processor/core.py`
- [x] FR7 Always returns `value_out`, `overflow`, `saturated`: `src/rohaan_processor/cli.py`, `src/rohaan_processor/models.py`
- [x] FR8 Unit test minimum coverage set: `tests/test_overflow_and_saturation.py` (+ parser/formatter/CLI tests)
