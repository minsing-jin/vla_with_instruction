# Context Pack (2026-03-09T13:00:00+09:00)

## Summary
- Added dry-run action logging and best-effort local injection.
- Added scripted atomic executor so the system can emit concrete actions for tests and surrogate evaluation.

## Reproduction
- `python3 -m instr_vla.cli session-actions --title 'Arena Ops' --genre tactics --rule-text 'Win: click deploy.' --control-text $'Left Click: select operative' --observation-json tests/fixtures/observation.json --out /tmp/ivla_actions.json`
- `python3 -m instr_vla.cli inject-actions --backend dry-run --actions-file /tmp/ivla_actions.json --log-path /tmp/ivla_actions.jsonl`
