# Evidence: S-013

## Commands
- `pytest -q tests/test_policy_training.py` rc=0
- `python3 -m instr_vla.cli train-policy --cases examples/policy_cases.json --out-dir /tmp/ivla_policy` rc=0
