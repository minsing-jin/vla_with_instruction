# Plan for S-002

## Steps
- Specify story scope and constraints.
- Break into file/module changes with small commits.
- Implement minimal change set.
- Add adversarial/regression tests (fail-first).
- Verify and record evidence.

## Files
- stories/<id>/story.md
- stories/<id>/plan.md
- stories/<id>/context_pack.md

## Implementer Commands
- `pytest -q tests/test_strategist.py`

## Test Plan
- `pytest -q tests/test_strategist.py`

## Verifier Commands
- `pytest -q tests/test_strategist.py`

## Rollback
- Revert story diff and rerun verifier commands.

## Risks
- Overly weak heuristics for unseen games
