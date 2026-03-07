# Plan for S-008

## Steps
- Add a session runner module that composes compiler, observer, strategist, and optional executor adapter.
- Expose a `session-once` CLI.
- Add tests for fixture capture and prebuilt observation JSON paths.
- Update README/PRD and record evidence.

## Files
- instr_vla/session/runner.py
- instr_vla/cli.py
- tests/test_session_runner.py
- README.md
- prd.json

## Implementer Commands
- `pytest -q tests/test_session_runner.py`

## Test Plan
- `pytest -q tests/test_session_runner.py`
- `python3 -m instr_vla.cli session-once ...`

## Verifier Commands
- `pytest -q tests/test_session_runner.py`
- `python3 -m instr_vla.cli session-once ...`
