# Evidence: S-003

- summary: Evidence gate passed

## Commands
- `builtin:specify-gidometa` rc=0 hash=52acd75a5213
- `builtin:planner` rc=0 hash=0ddcc937a00a
- `builtin:context-scribe` rc=0 hash=a9848ea4b4fa
- `pytest -q tests/test_tiny_vla_adapter.py` rc=0 hash=d29444304d1b
- `pytest -q tests/test_tiny_vla_adapter.py` rc=0 hash=d29444304d1b
- `pytest -q tests/test_tiny_vla_adapter.py` rc=0 hash=d29444304d1b
- `python3 -m instr_vla.cli resolve-tiny-vla >/dev/null` rc=0 hash=856effd778cc
- `builtin:issue-tiger` rc=0 hash=218c529d61f7
- `python3 -m instr_vla.cli resolve-tiny-vla >/dev/null` rc=0 hash=856effd778cc
- `pytest -q tests/test_tiny_vla_adapter.py` rc=0 hash=783cfd49bfac
- `pytest -q tests/test_tiny_vla_adapter.py` rc=0 hash=783cfd49bfac
- `pytest -q tests/test_tiny_vla_adapter.py` rc=0 hash=783cfd49bfac
- `python3 -m instr_vla.cli resolve-tiny-vla >/dev/null` rc=0 hash=f975134efa43
- `python3 -m instr_vla.cli resolve-tiny-vla >/dev/null` rc=0 hash=f975134efa43

## Soft Gate Scores
- coverage: 6/10
- complexity: 9/10
- maintainability: 6/10
- security: 7/10
- performance: 7/10

## Devils Advocate
- no tech_stack_options provided; devil's-advocate comparison skipped

