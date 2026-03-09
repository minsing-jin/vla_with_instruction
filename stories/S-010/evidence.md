# Evidence: S-010

## Commands
- `pytest -q tests/test_injection.py` rc=0
- `python3 -m instr_vla.cli inject-actions --backend dry-run --actions-file /tmp/ivla_actions.json --log-path /tmp/ivla_actions.jsonl` rc=0
