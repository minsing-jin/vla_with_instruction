# Plan for S-009

## Steps
- Add session logging module for run-directory persistence.
- Extend `session-once` CLI with `--run-dir`.
- Add tests for direct persistence and CLI persistence.
- Update docs and PRD artifacts.

## Files
- instr_vla/session/logging.py
- instr_vla/cli.py
- tests/test_session_logging.py
- README.md
- prd.json

## Implementer Commands
- `pytest -q tests/test_session_logging.py`

## Test Plan
- `pytest -q tests/test_session_logging.py`
- `python3 -m instr_vla.cli session-once --run-dir ...`

## Verifier Commands
- `pytest -q tests/test_session_logging.py`
- `python3 -m instr_vla.cli session-once --run-dir ...`
