# Evidence: S-014

## Commands
- `pytest -q tests/test_policy_tune.py` rc=0
- `python3 -m instr_vla.cli tune-policy --cases examples/policy_cases.json --run-dir /tmp/ivla_policy_tune --max-trials 8` rc=0
