# Evidence: S-015

## Commands
- `pytest -q tests/test_research_discussion.py` rc=0
- `python3 -m instr_vla.cli research-cycle --benchmark-cases examples/benchmark_cases.json --policy-cases examples/policy_cases.json --run-dir /tmp/ivla_cycle_review` rc=0
- `test -f /tmp/ivla_cycle_review/bus/discussion_summary.json` rc=0
- `test -f /tmp/ivla_cycle_review/next_plan.json` rc=0
