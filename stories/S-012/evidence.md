# Evidence: S-012

## Commands
- `pytest -q tests/test_auto_improve.py` rc=0
- `python3 -m instr_vla.cli auto-improve --cases examples/benchmark_cases.json --run-dir /tmp/ivla_auto --max-trials 6` rc=0
