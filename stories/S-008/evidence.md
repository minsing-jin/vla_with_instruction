# Evidence: S-008

- summary: One-shot session orchestration verified through fixture capture and optional executor command generation.

## Commands
- `pytest -q tests/test_session_runner.py` rc=0
- `python3 -m instr_vla.cli session-once --title 'Arena Ops' --genre tactics --rule-text 'Win: capture two zones. Lose: if all operatives are down.' --control-text $'Left Click: select operative\nR: reload\nCTRL+1: control group one' --capture-backend fixture --image-path tests/fixtures/pixel.png --out-dir /tmp/ivla_session --summary 'operators waiting' --ui-element 'deploy button' --human-command 'click deploy' --resolve-executor --out /tmp/ivla_session_bundle.json` rc=0
