# Evidence: S-016

## Commands
- `pytest -q tests/test_research_cycle.py` rc=0
- `python3 -m instr_vla.cli research-cycle --benchmark-cases examples/benchmark_cases.json --policy-cases examples/policy_cases.json --run-dir /tmp/ivla_cycle` rc=0
- `test -f /tmp/ivla_cycle/cycle_result.json` rc=0
- `test -f /tmp/ivla_cycle/bus/discussion_summary.json` rc=0
