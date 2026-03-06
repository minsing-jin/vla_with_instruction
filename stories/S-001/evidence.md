# Evidence: S-001

- summary: Evidence gate passed

## Commands
- `builtin:specify-gidometa` rc=0 hash=b4bc9c8297f8
- `builtin:planner` rc=0 hash=36a27418ed98
- `builtin:context-scribe` rc=0 hash=6fd67af9c7bc
- `pytest -q tests/test_types.py` rc=0 hash=08f48621fdda
- `pytest -q tests/test_types.py` rc=0 hash=865b69ae62de
- `pytest -q tests/test_types.py` rc=0 hash=08f48621fdda
- `python3 -m instr_vla.cli agent-roles >/dev/null` rc=0 hash=0831b28234de
- `builtin:issue-tiger` rc=0 hash=218c529d61f7
- `python3 -m instr_vla.cli resolve-tiny-vla >/dev/null` rc=0 hash=856effd778cc
- `pytest -q tests/test_types.py` rc=0 hash=333aaa26a277
- `pytest -q tests/test_types.py` rc=0 hash=333aaa26a277
- `pytest -q tests/test_types.py` rc=0 hash=333aaa26a277
- `python3 -m instr_vla.cli agent-roles >/dev/null` rc=0 hash=50cac4148d21
- `python3 -m instr_vla.cli resolve-tiny-vla >/dev/null` rc=0 hash=f975134efa43

## Soft Gate Scores
- coverage: 6/10
- complexity: 9/10
- maintainability: 6/10
- security: 7/10
- performance: 7/10

## Devils Advocate
- no tech_stack_options provided; devil's-advocate comparison skipped

