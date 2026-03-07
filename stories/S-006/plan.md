# Plan for S-006

## Steps
- Add deterministic compiler module for text -> `GameSpec`.
- Extend CLI with `compile-game-spec` command.
- Add regression tests for parsing and CLI output.
- Update README and PRD artifacts.
- Verify with targeted pytest and CLI smoke.

## Files
- instr_vla/specs/compiler.py
- instr_vla/cli.py
- tests/test_spec_compiler.py
- README.md
- prd.json

## Implementer Commands
- `pytest -q tests/test_spec_compiler.py`

## Test Plan
- `pytest -q tests/test_spec_compiler.py`
- `python3 -m instr_vla.cli compile-game-spec ...`

## Verifier Commands
- `pytest -q tests/test_spec_compiler.py`
- `python3 -m instr_vla.cli compile-game-spec ...`
