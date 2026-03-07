# Plan for S-007

## Steps
- Add `instr_vla.desktop` abstraction and concrete backends.
- Implement fixture capture for deterministic tests.
- Implement local capture with optional dependencies and graceful errors.
- Extend CLI with `capture-observation`.
- Update README/PRD and verify with pytest plus CLI smoke.

## Files
- instr_vla/desktop/base.py
- instr_vla/desktop/fixture.py
- instr_vla/desktop/local.py
- instr_vla/cli.py
- tests/test_desktop_capture.py

## Implementer Commands
- `pytest -q tests/test_desktop_capture.py`

## Test Plan
- `pytest -q tests/test_desktop_capture.py`
- `python3 -m instr_vla.cli capture-observation ...`

## Verifier Commands
- `pytest -q tests/test_desktop_capture.py`
- `python3 -m instr_vla.cli capture-observation ...`
